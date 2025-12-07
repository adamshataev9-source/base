class Product:
    def __init__(self, name: str, price: int, desc: str):
        self.name = name
        self.price = price
        self.desc = desc 

    def get_info(self): 
        return f"Info: name: {self.name}, price: {self.price}"
    