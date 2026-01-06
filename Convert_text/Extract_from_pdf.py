
import fitz  # PyMuPDF


pdf_path = r"C:\Users\Admin\Desktop\A_Maulik\Convert_text\Divyesh_Resume.pdf"  # <-- put your PDF file name here

try:
    doc = fitz.open(pdf_path)
except Exception as e:
    print("Could not open PDF:", e)
    exit()

full_text = ""


for page_num in range(len(doc)):
    page = doc[page_num]
    text = page.get_text()

    full_text += f"\n--- Page {page_num+1} ---\n"
    full_text += text

# Print extracted text
print(full_text)

# Optionally save to a TXT file
with open("extracted_text.txt", "w", encoding="utf-8") as f:
    f.write(full_text)

print("\nText extraction completed. Saved to extracted_text.txt")




