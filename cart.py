def cart_total(items, coupon=None):
    """items: list of dicts like {"price": 10.0, "qty": 2}"""
    if coupon and coupon.upper() != "SAVE20":
        raise ValueError("unknown coupon")
    if not items:
        return 0.00
    subtotal = 0
    for item in items:
        qty = item["qty"]
        if not isinstance(qty, int) or qty <= 0 or item["price"] < 0:
            raise ValueError("invalid quantity or price")
        subtotal += item["price"] * item["qty"]
    subtotal = round(subtotal, 2)
    if subtotal >= 100:
        subtotal = subtotal * 0.90

    if coupon and coupon.upper() == "SAVE20" and subtotal >= 50:
        subtotal = subtotal - 20

    shipping = 0 if subtotal >= 50 else 5

    return round(subtotal + shipping, 2)