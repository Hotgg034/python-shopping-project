def apply_discount(price, discount):
    if price < 0:
        return "Error: Price cannot be negative"
    if discount < 0 or discount > 100:
        return "Error: Invalid discount"
    return price - (price * discount / 100)
