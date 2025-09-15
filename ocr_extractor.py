import easyocr
import re

# Initialize the reader for English and Hindi
# Add other languages as needed e.g., ['en', 'hi', 'mr'] for Marathi
reader = easyocr.Reader(['en', 'hi']) 

def extract_text_from_image(image_path):
    """Reads an image and returns all extracted text."""
    results = reader.readtext(image_path, detail=0, paragraph=True)
    full_text = " ".join(results)
    print("--- Extracted Text ---")
    print(full_text)
    print("----------------------")
    return full_text

def validate_declarations(text):
    """A simple rule engine to check for mandatory fields."""
    # This rule engine is configurable, as per your project's goal [cite: 28]
    rules = {
        "MRP": r"(m\.r\.p|mrp|maximum retail price)[\s.:]*₹?[\s]*([\d,]+\.?\d*)",
        "Net Quantity": r"(net wt|net quantity)[\s.:]*([\d]+\s?(g|kg|ml|l))",
        "Country of Origin": r"(country of origin)[\s.:]*(india|china|usa)",
        "Date of Manufacture": r"(mfg\.? date|date of manufacture)[\s.:]*(\d{2}/\d{4})",
        "Consumer Care": r"(consumer care|customer care)[\s.:]*(\S+@\S+)", # Checks for an email
    }
    
    violations = []
    compliance_data = {}
    
    for field, pattern in rules.items():
        # Use re.IGNORECASE for case-insensitive matching
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            # Found the field, store the value (the second captured group)
            compliance_data[field] = match.group(2).strip()
        else:
            # Field is missing
            violations.append(f"Missing Declaration: {field}")
            
    # Calculate a simple compliance score [cite: 19]
    score = (len(rules) - len(violations)) / len(rules) * 100
    
    print(f"\nCompliance Score: {score:.2f}%")
    print("Detected Data:", compliance_data)
    print("Violations:", violations)
    
    return {"score": score, "data": compliance_data, "violations": violations}

if __name__ == "__main__":
    extracted_text = extract_text_from_image('product_image.jpg')
    validation_results = validate_declarations(extracted_text)