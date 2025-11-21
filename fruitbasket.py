#create a class fruitbasket(fruit_name,price per kg). overload '+' operator that adds two fruit baskets with unique fruits having least price from 2 baskets

class FruitBasket:
    def __init__(self, fruits):
        # fruits as a dictionary: {'apple': 120, 'banana': 60}
        self.fruits = fruits

    def __add__(self, other):
        combined = self.fruits.copy()

        for fruit, price in other.fruits.items():
            if fruit in combined:
                # Keep the least price if fruit appears in both baskets
                combined[fruit] = min(combined[fruit], price)
            else:
                combined[fruit] = price

        return FruitBasket(combined)

    def display(self):
        print("Fruit Basket Details:")
        for fruit, price in self.fruits.items():
            print(f"{fruit} : ₹{price} per kg")


basket1 = FruitBasket({'apple': 120, 'banana': 60, 'mango': 150})
basket2 = FruitBasket({'banana': 55, 'orange': 80, 'apple': 130})

print("Basket 1:")
basket1.display()
print("\nBasket 2:")
basket2.display()


basket3 = basket1 + basket2
print("\nCombined Basket (Unique fruits, least price):")
basket3.display()
