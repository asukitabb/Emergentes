import pytesseract
from PIL import Image

# Si Tesseract no está en PATH, descomenta y ajusta la ruta:
# pytesseract.pytesseract.tesseract_cmd = r"C:\\Program Files\\Tesseract-OCR\\tesseract.exe"

def extract_text(image_path):
    img = Image.open(image_path)
    text = pytesseract.image_to_string(img, lang="eng")
    return text
