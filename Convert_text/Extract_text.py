# import streamlit as st
# import easyocr
# import cv2
# import numpy as np
# import tempfile
#
# # Load OCR reader once
# reader = easyocr.Reader(['en'])
#
# st.title("📄 Image Text Extractor (EasyOCR)")
# st.write("Upload an image to extract text with line-by-line formatting.")
#
# uploaded_file = st.file_uploader("Upload Image", type=["jpg", "jpeg", "png"])
#
# if uploaded_file:
#     # Save file to temp location
#     temp_file = tempfile.NamedTemporaryFile(delete=False)
#     temp_file.write(uploaded_file.read())
#     image_path = temp_file.name
#
#     # Load image
#     img = cv2.imread(image_path)
#
#     # Show image
#     st.image(img, channels="BGR", caption="Uploaded Image")
#
#     # OCR
#     st.write("🔍 Extracting text... please wait")
#
#     results = reader.readtext(img, detail=1)
#
#     # Sort by Y coordinate
#     results = sorted(results, key=lambda x: x[0][0][1])
#
#     # Group lines by Y-position
#     lines = []
#     current_line = []
#     last_y = None
#
#     for (bbox, text, prob) in results:
#         y = bbox[0][1]
#
#         if last_y is None:
#             last_y = y
#
#         if abs(y - last_y) > 15:   # New line
#             lines.append(current_line)
#             current_line = []
#             last_y = y
#
#         current_line.append(text)
#
#     if current_line:
#         lines.append(current_line)
#
#     # Final output
#     st.subheader("📌 Extracted Text (Formatted Like Image)")
#     final_text = ""
#
#     for line in lines:
#         line_text = " ".join(line)
#         st.write(line_text)
#         final_text += line_text + "\n"
#
#     # Download text
#     st.download_button(
#         label="⬇ Download Extracted Text",
#         data=final_text,
#         file_name="extracted_text.txt"
#     )


import streamlit as st
import easyocr
import cv2
import numpy as np
import fitz  # PyMuPDF
import tempfile

# ---------------------------
# EasyOCR Reader
# ---------------------------
reader = easyocr.Reader(['en','hi'])

st.title("📄 Text Extractor from Image & PDF")
st.write("Upload an image or PDF to extract text with formatting.")

uploaded_file = st.file_uploader("Upload Image or PDF", type=["jpg", "jpeg", "png", "pdf"])

if uploaded_file:
    # ---------------------------
    # PDF Handling
    # ---------------------------
    if uploaded_file.type == "application/pdf":
        # Save uploaded PDF temporarily
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
            tmp.write(uploaded_file.read())
            pdf_path = tmp.name

        try:
            doc = fitz.open(pdf_path)
        except Exception as e:
            st.error(f"Could not open PDF: {e}")
            st.stop()

        full_text = ""
        for page_num in range(len(doc)):
            page = doc[page_num]
            text = page.get_text()
            full_text += f"\n--- Page {page_num+1} ---\n"
            full_text += text

        st.subheader("📌 Extracted Text from PDF")
        st.text_area("Text Output", full_text, height=400)

        # Download
        st.download_button(
            label="⬇ Download Extracted Text",
            data=full_text,
            file_name="extracted_text.txt"
        )

    # ---------------------------
    # Image Handling
    # ---------------------------
    else:
        # Save uploaded image temporarily
        temp_file = tempfile.NamedTemporaryFile(delete=False)
        temp_file.write(uploaded_file.read())
        image_path = temp_file.name

        # Load image
        img = cv2.imread(image_path)

        # Show uploaded image
        st.image(img, channels="BGR", caption="Uploaded Image")

        # OCR with EasyOCR
        st.write("🔍 Extracting text from image...")

        results = reader.readtext(img, detail=1)
        results = sorted(results, key=lambda x: x[0][0][1])  # Sort top → bottom

        # Group lines by Y-position
        lines = []
        current_line = []
        last_y = None

        for (bbox, text, prob) in results:
            y = bbox[0][1]

            if last_y is None:
                last_y = y

            if abs(y - last_y) > 15:  # new line
                lines.append(current_line)
                current_line = []
                last_y = y

            current_line.append(text)

        if current_line:
            lines.append(current_line)

        # Prepare final text
        final_text = ""
        for line in lines:
            line_text = " ".join(line)
            st.write(line_text)
            final_text += line_text + "\n"

        # Download extracted text
        st.download_button(
            label="⬇ Download Extracted Text",
            data=final_text,
            file_name="extracted_text.txt"
        )
