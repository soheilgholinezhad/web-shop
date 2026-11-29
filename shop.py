def apply_discount(price, percent):

    return price * (100 - percent) / 100
    
def add_tax(price, rate=0.09):
    return price * (1 + rate)

class Product:
    def __init__(self, sku, name, price):

        if not sku:
        raise ValueError("sku is required")
        self.sku = sku
        self.name = name
        self.price = price

def low_stock(stock, limit=5):
    return [sku for sku, qty in stock.items() if qty < limit]
        
def out_of_stock(stock):
    return [sku for sku, qty in stock.items() if qty == 0]
