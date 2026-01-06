import easyocr
import cv2
import numpy as np

# Load OCR reader
reader = easyocr.Reader(['en','hi'])

# Load image
image_path = r"C:\Users\Admin\Downloads\1743777362_new-project-1.jpg"
img = cv2.imread(image_path)

# Read with details (bounding boxes)

results = reader.readtext(img, detail=1)

# Sort by Y-coordinate (top to bottom)
results = sorted(results, key=lambda x: x[0][0][1])

# Group lines by Y-position
lines = []
current_line = []
last_y = None

for (bbox, text, prob) in results:
    y = bbox[0][1]  # Y coordinate top-left of box

    if last_y is None:
        last_y = y

    # If new line detected (difference > threshold)
    if abs(y - last_y) > 15:
        lines.append(current_line)
        current_line = []
        last_y = y

    current_line.append(text)

# Add the last collected line
if current_line:
    lines.append(current_line)

# Print nicely line-by-line
print("\nExtracted Text (Formatted Like Image):\n")
for line in lines:
    print(" ".join(line))


