from shop.logic import discounts
class Cart:
    def __init__(self):
        self.total_price = 0
        self.products = []

    def __len__(self):
        return len(self.products)

    def __contains__(self, item):
        return item in self.products

    def __str__(self):
        data = ""
        for product in self.products:
            data = data + f"{product}\n"

        return data

    def __getitem__(self, index):
        return self.products[index]

    def add_product(self, product):
        self.products.append(product)
        self.total_price = self.total_price + product.price

    def remove_product(self, product):
        if self.products.__contains__(product):
            for item in self.products:
                if item == product:
                    self.products.remove(item)
                    break

    def apply_discounts(self):
        final_discount = 0
        for product in self.products:
            final_discount = final_discount + (discounts.discounts[product.category] * product.price)

        self.total_price = self.total_price - final_discount

    def sort_price_asc(self):
        if len(self.products) == 0:
            return

        temp_list = self.products
        for j in range(len(temp_list)):
            for i in range(len(temp_list)-1):
                if temp_list[i+1] < temp_list[i]:
                    temp = temp_list[i]
                    temp_list[i] = temp_list[i+1]
                    temp_list[i+1] = temp
        self.products = temp_list

    def display_category(self, category):
        data = ""
        for product in self.products:
            if product.category == category:
                data = data + f"{product}\n"
        print(data)