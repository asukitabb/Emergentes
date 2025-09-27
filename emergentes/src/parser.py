import re

def parse_invoice(text):
    data = {}

    # Invoice number
    invoice_no = re.search(r"Invoice no:\s*(\d+)", text, re.IGNORECASE)
    if invoice_no:
        data["invoice_no"] = invoice_no.group(1)

    # Total
    total = re.search(r"Total\s*\$?\s*([\d.,]+)", text, re.IGNORECASE)
    if total:
        data["total"] = float(total.group(1).replace(",", "."))

    # Net worth (puede leerse distinto en OCR)
    net = re.search(r"(Net worth|Net wort|Subtotal)\s*\$?\s*([\d.,]+)", text, re.IGNORECASE)
    if net:
        data["net_worth"] = float(net.group(2).replace(",", "."))

    # VAT (o IVA en español)
    vat = re.search(r"(VAT|IVA)\s*\$?\s*([\d.,]+)", text, re.IGNORECASE)
    if vat:
        data["vat"] = float(vat.group(2).replace(",", "."))

    return data
