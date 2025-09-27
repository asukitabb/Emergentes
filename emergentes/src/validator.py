def validate(data):
    # Verificar que existan todos los campos necesarios
    if "net_worth" not in data or "vat" not in data or "total" not in data:
        data["validation"] = "incomplete"
        return data

    expected_total = round(data["net_worth"] + data["vat"], 2)
    data["validation"] = "correct" if abs(data["total"] - expected_total) < 0.01 else "incorrect"
    return data
