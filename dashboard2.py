import streamlit as st
# Make sure you have easyocr and opencv-python installed: pip install easyocr opencv-python
from utils import extract_text_from_image, validate_declarations 
import os

st.set_page_config(page_title="PackAlyzer Compliance Checker", layout="wide")
st.title("📦 PackAlyzer - Automated Compliance Checker")

# --- DEMO MODE ---
# We will use a locally saved image to ensure the demo works.
IMAGE_PATH = "product_image.jpg"

st.info("ℹ️ Demo Mode: This app will analyze the locally saved `product_image.jpg`.")

if not os.path.exists(IMAGE_PATH):
    st.error(f"Error: The file '{IMAGE_PATH}' was not found. Please save the product image in your project folder.")
else:
    if st.button("Analyze Product Image"):
        with st.spinner("Running OCR and checking rules..."):
            
            # Step 1: Display the local image
            st.subheader("Compliance Report")
            col1, col2 = st.columns(2)
            
            with col1:
                st.image(IMAGE_PATH, caption="Product Image to Analyze", width=300)

            # Step 2: Run the OCR and Rule Engine on the local file
            extracted_text = extract_text_from_image(IMAGE_PATH)
            
            if extracted_text:
                validation_results = validate_declarations(extracted_text)
                
                with col1:
                    st.metric("Compliance Score", f"{validation_results.get('score', 0):.2f}%")
                
                with col2:
                    st.info("✅ Detected Declarations")
                    st.json(validation_results.get('data', {}))
                    
                    st.error("🚨 Violations Found")
                    if validation_results.get('violations'):
                        for violation in validation_results.get('violations', []):
                            st.write(f"- {violation}")
                    else:
                        st.success("No violations found!")
            else:
                st.error("OCR failed to extract any text from the image.")