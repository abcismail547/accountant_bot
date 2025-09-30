import json
import re
import google.generativeai as genai
import config

# Configure Gemini
genai.configure(api_key=config.GEMINI_API_KEY)


def parse_expense_with_gemini(text):
    """Use Gemini to parse expense information from text"""
    model = genai.GenerativeModel('gemini-2.5-flash')
    
    prompt = f"""
    Extract expense information from the following text and return ONLY a JSON object with these exact fields:
    - amount: the numerical amount (just the number, no currency)
    - description: what was purchased
    - place: where it was purchased (if mentioned, otherwise "Not specified")
    
    Text: "{text}"
    
    Return ONLY valid JSON, nothing else. Example format:
    {{"amount": 150, "description": "dinner", "place": "local restaurant"}}
    """
    
    try:
        response = model.generate_content(prompt)
        # Extract JSON from response
        response_text = response.text.strip()
        
        # Remove markdown code blocks if present
        response_text = re.sub(r'```json\s*|\s*```', '', response_text)
        
        data = json.loads(response_text)
        return data
    except Exception as e:
        print(f"Gemini parsing error: {e}")
        return None


def parse_expense_fallback(text):
    """Fallback parser if Gemini fails"""
    # Try to extract amount
    amount_match = re.search(r'(\d+(?:\.\d{1,2})?)\s*(?:taka|tk|৳)?', text.lower())
    if not amount_match:
        return None
    
    amount = float(amount_match.group(1))
    
    # Remove amount from text to get description
    description = text[:amount_match.start()] + text[amount_match.end():]
    description = description.strip()
    
    # Try to find place after 'at' keyword
    place = "Not specified"
    place_match = re.search(r'\bat\s+(.+)$', description, re.IGNORECASE)
    if place_match:
        place = place_match.group(1).strip()
        description = description[:place_match.start()].strip()
    
    return {
        'amount': amount,
        'description': description if description else 'Purchase',
        'place': place
    }


def parse_expense(text):
    """Main function to parse expense from text"""
    # Try parsing with Gemini first
    expense_data = parse_expense_with_gemini(text)
    
    # Fallback to regex parser
    if not expense_data:
        expense_data = parse_expense_fallback(text)
    
    return expense_data
