# OCR Invoice Checker (Tesseract OCR)

## Descripción
Aplicación para extraer información de facturas (imágenes) usando Tesseract OCR local y validar cálculos como sumatorias.

## Instalación
1. Instala Tesseract OCR en tu sistema:
   - Windows: https://github.com/UB-Mannheim/tesseract/wiki
   - Linux/Mac: `sudo apt-get install tesseract-ocr` o `brew install tesseract`
2. Instala dependencias de Python:
```bash
pip install -r requirements.txt
```

## Uso
1. Coloca imágenes en la carpeta `data/`.
2. Ejecuta:
```bash
python src/main.py
```

## Dependencias
- pytesseract
- pillow
- pandas
