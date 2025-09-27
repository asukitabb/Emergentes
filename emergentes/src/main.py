import os
from ocr_reader import extract_text
from parser import parse_invoice
from validator import validate

def main():
    folder = "data"
    results = []

    for file in os.listdir(folder):
        if file.endswith((".png", ".jpg", ".jpeg")):
            print(f"Procesando {file}...")

            # Leer texto con OCR
            text = extract_text(os.path.join(folder, file))
            print("Texto OCR extraído:\n", text)  # 👈 Debug para ver qué reconoció

            # Parsear datos
            parsed = parse_invoice(text)
            print("Datos parseados:", parsed)

            # Validar
            if parsed:
                validated = validate(parsed)
                results.append(validated)
                print("Resultado validación:", validated)
            print("-" * 50)

    return results

if __name__ == "__main__":
    main()
