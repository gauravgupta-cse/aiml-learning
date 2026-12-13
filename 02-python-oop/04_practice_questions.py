# Product Store
# design and create an online store for products(name,price).
# track total products being created
# create a static method to calculate discount on each product based on a % parameter
class product:
    c=0
    def __init__(self,name,price):
        self.name=name
        self.price=price
        product.c=product.c+1

    def get_info(self):
        print(f" price of {self.name} is rs. {self.price}")

    @classmethod
    def get_count(cls):
        print(f"{cls.c}")

    @staticmethod
    def final_price(price,per):
        finalprice=price-(price*per/100)
        print(finalprice)

p1=product("mobile",20000)
p2=product("tablet",10000)
p1.get_info()
product.get_count()
p1.final_price(p1.price,10)