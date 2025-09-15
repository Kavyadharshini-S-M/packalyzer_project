import streamlit as st
# Notice we are ONLY importing the functions that exist in your utils.py file
from utils import extract_text_from_image, validate_declarations
import os

st.set_page_config(page_title="PackAlyzer Compliance Checker", layout="wide")
st.title("📦 PackAlyzer - Automated Compliance Checker")

# --- DEMO MODE ---
# Define the path to the local image.
IMAGE_PATH = "product_image.jpg"

st.info("ℹ️ **Demo Mode:** This app will analyze the locally saved `product_image.jpg`.")

# Check if the user has saved the file first.
if not os.path.exists(IMAGE_PATH):
    st.error(f"Error: The file '{IMAGE_PATH}' was not found. Please save the product image in your project folder first.")
else:
    # The main button to trigger the analysis.
    if st.button("Analyze Product Image"):
        with st.spinner("Running OCR and checking rules..."):
            
            st.subheader("Compliance Report")
            col1, col2 = st.columns(2)

            with col1:
                st.image(IMAGE_PATH, caption="Analyzed Product Image")

            # Run the AI analysis from utils.py
            extracted_text = extract_text_from_image(IMAGE_PATH)
            
            if extracted_text:
                validation_results = validate_declarations(extracted_text)
                
                with col1:
                    st.metric("Compliance Score", f"{validation_results.get('score', 0):.2f}%")
                
                with col2:
                    st.info("✅ **Detected Declarations**")
                    st.json(validation_results.get('data', {}))
                    
                    st.error("🚨 **Violations Found**")
                    violations = validation_results.get('violations', [])
                    if violations:
                        for v in violations:
                            st.write(f"- {v}")
                    else:
                        st.success("No violations found!")
            else:
                st.error("OCR failed to extract any text from the image. The image may not have clear text.")