import io
import json
import re
from PIL import Image
import google.generativeai as genai
import config

# Configure Gemini
genai.configure(api_key=config.GEMINI_API_KEY)


def process_receipt_image(image_bytes):
    """
    Process receipt image using Gemini Vision API
    
    Args:
        image_bytes: Image data in bytes
        
    Returns:
        dict: Parsed receipt data or None if failed
    """
    try:
        # Load image
        image = Image.open(io.BytesIO(image_bytes))
        
        # Use Gemini Vision model
        model = genai.GenerativeModel('gemini-2.5-flash')
        
        prompt = """
        Analyze this receipt image and extract the following information:
        1. Total amount paid (just the number, no currency symbols)
        2. Store/merchant name
        3. Date of purchase (in YYYY-MM-DD format if available)
        4. List of items purchased (if clearly visible)
        
        Return the information in the following JSON format:
        {
            "amount": <total_amount_number>,
            "place": "<store_name>",
            "date": "<YYYY-MM-DD or null if not found>",
            "items": [
                {"name": "<item_name>", "price": <item_price>},
                ...
            ],
            "description": "<brief description of purchase>"
        }
        
        If the image is not a receipt or you cannot extract the information, return:
        {"error": "Unable to process receipt"}
        
        Return ONLY valid JSON, nothing else.
        """
        
        response = model.generate_content([prompt, image])
        response_text = response.text.strip()
        
        # Remove markdown code blocks if present
        response_text = re.sub(r'```json\s*|\s*```', '', response_text)
        
        data = json.loads(response_text)
        
        # Check for error
        if 'error' in data:
            return None
        
        # Validate required fields
        if 'amount' not in data or 'place' not in data:
            return None
        
        # Create description from items if not provided
        if 'description' not in data or not data['description']:
            if 'items' in data and data['items']:
                item_names = [item['name'] for item in data['items'][:3]]
                data['description'] = ', '.join(item_names)
                if len(data['items']) > 3:
                    data['description'] += f' and {len(data['items']) - 3} more items'
            else:
                data['description'] = 'Purchase'
        
        return data
        
    except Exception as e:
        print(f"Error processing receipt image: {e}")
        return None


def extract_receipt_text_fallback(image_bytes):
    """
    Fallback method to extract text from receipt using Gemini
    Returns raw text extraction without structured parsing
    
    Args:
        image_bytes: Image data in bytes
        
    Returns:
        str: Extracted text or None if failed
    """
    try:
        image = Image.open(io.BytesIO(image_bytes))
        model = genai.GenerativeModel('gemini-1.5-flash')
        
        prompt = "Extract all text from this receipt image. Return only the text, nothing else."
        
        response = model.generate_content([prompt, image])
        return response.text.strip()
        
    except Exception as e:
        print(f"Error extracting text from receipt: {e}")
        return None


def validate_receipt_data(receipt_data):
    """
    Validate receipt data structure
    
    Args:
        receipt_data: Dictionary containing receipt information
        
    Returns:
        bool: True if valid, False otherwise
    """
    if not receipt_data:
        return False
    
    # Check required fields
    if 'amount' not in receipt_data:
        return False
    
    # Validate amount is a number
    try:
        float(receipt_data['amount'])
    except (ValueError, TypeError):
        return False
    
    # Ensure place exists
    if 'place' not in receipt_data or not receipt_data['place']:
        receipt_data['place'] = 'Not specified'
    
    # Ensure description exists
    if 'description' not in receipt_data or not receipt_data['description']:
        receipt_data['description'] = 'Purchase'
    
    return True


def format_receipt_summary(receipt_data):
    """
    Format receipt data into a readable summary
    
    Args:
        receipt_data: Dictionary containing receipt information
        
    Returns:
        str: Formatted summary text
    """
    summary = f"📄 Receipt processed successfully!\n\n"
    summary += f"💰 Total Amount: ৳{receipt_data['amount']:.2f}\n"
    summary += f"🏪 Place: {receipt_data['place']}\n"
    summary += f"📝 Description: {receipt_data['description']}\n"
    
    if 'date' in receipt_data and receipt_data['date']:
        summary += f"📅 Receipt Date: {receipt_data['date']}\n"
    
    if 'items' in receipt_data and receipt_data['items']:
        summary += f"\n🛒 Items ({len(receipt_data['items'])}):\n"
        for item in receipt_data['items'][:5]:  # Show max 5 items
            summary += f"  • {item['name']}: ৳{item['price']:.2f}\n"
        
        if len(receipt_data['items']) > 5:
            summary += f"  ... and {len(receipt_data['items']) - 5} more items\n"
    
    return summary
