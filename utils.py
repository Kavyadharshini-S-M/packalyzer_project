import easyocr
import re

# --- 1. OCR EXTRACTION FUNCTION ---
# This function is required by your dashboard.
reader = easyocr.Reader(['en'])

def extract_text_from_image(image_path):
    """Reads a local image and returns all extracted text."""
    try:
        results = reader.readtext(image_path, detail=0, paragraph=True)
        full_text = " ".join(results)
        print(f"--- Extracted Text ---\n{full_text}\n----------------------")
        return full_text
    except Exception as e:
        print(f"Error during OCR: {e}")
        return ""

# --- 2. THE FINAL, CORRECTED VALIDATION RULE ENGINE ---
def validate_declarations(text):
    """
    Checks the extracted text against a set of smarter, more flexible rules.
    """
    # NOTE: The Rupee symbol has been removed from the pattern to avoid encoding errors.
    # The patterns 'rs' and 'inr' are more reliable with OCR.
    mrp_pattern = r"(m\.r\.p|mrp|rs\.?|inr|price)[\s.:]*([\d,]+\.?\d*)"
    
    # Flexible pattern for Net Quantity
    net_quantity_pattern = r"([\d,]+\.?\d*)\s?(g|gm|gms|kg|kgs|ml|l)\b"
    
    # Expanded pattern for Country of Origin
    origin_pattern = r"(country of origin|origin|made in)[\s.:]*(india|china|usa|karnataka|bangalore|delhi|maharashtra)"

    rules = {
        "MRP": mrp_pattern,
        "Net Quantity": net_quantity_pattern,
        "Country of Origin": origin_pattern,
    }
    
    violations = []
    compliance_data = {}
    
    for field, pattern in rules.items():
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            # Logic to correctly extract the matched data
            if field == "MRP":
                 compliance_data[field] = match.group(2).strip()
            elif field == "Net Quantity":
                compliance_data[field] = f"{match.group(1)} {match.group(2)}"
            elif field == "Country of Origin":
                found_origin = match.group(2)
                if found_origin.lower() in ["karnataka", "delhi", "maharashtra"]:
                    compliance_data[field] = "India"
                else:
                    compliance_data[field] = found_origin
        else:
            violations.append(f"Missing Declaration: {field}")
            
    score = (len(rules) - len(violations)) / len(rules) * 100
    
    return {"score": score, "data": compliance_data, "violations": violations}