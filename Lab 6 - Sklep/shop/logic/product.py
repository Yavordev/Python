class Product:
    def __init__(self, name, price, category):
        self.name = name
        self.price = price
        self.category = category

    def __str__(self):
        return f"Name: {self.name} Price: {self.price} Category: {self.category}"

    def __repr__(self):
        return f"Product('{self.name}', '{self.price}', '{self.category}')"

    def __eq__(self, other):
        return self.name == other.name and self.category == other.category

    def __lt__(self, other):
        return self.price < other.price

    def __len__(self):
        return len(self.name)