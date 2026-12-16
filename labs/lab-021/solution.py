def check_amount(value):
    kind = type(value).__name__
    if value is None:
        return {"ok": False, "kind": kind, "reason": "amount is missing"}
    if isinstance(value, bool):
        return {"ok": False, "kind": kind, "reason": "boolean is not an amount"}
    if isinstance(value, float):
        return {"ok": False, "kind": kind, "reason": "use integer cents"}
    if isinstance(value, int):
        if value < 0:
            return {"ok": False, "kind": kind, "reason": "negative amount"}
        return {"ok": True, "kind": kind, "reason": "valid integer amount"}
    if isinstance(value, str):
        text = value.strip()
        if not text:
            return {"ok": False, "kind": kind, "reason": "empty text"}
        digits = text[1:] if text.startswith(("+", "-")) else text
        if not digits.isdigit():
            return {"ok": False, "kind": kind, "reason": "whole cents required"}
        if int(text) < 0:
            return {"ok": False, "kind": kind, "reason": "negative amount"}
        return {"ok": True, "kind": kind, "reason": "valid text amount"}
    return {"ok": False, "kind": kind, "reason": "unsupported type"}
