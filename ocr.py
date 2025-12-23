import cv2
import pytesseract

# Tell pytesseract where Tesseract is installed (Windows)
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

image = cv2.imread("document.png")

if image is None:
    print("Error: document.png not found")
else:
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    text = pytesseract.image_to_string(gray)
    print(text)
