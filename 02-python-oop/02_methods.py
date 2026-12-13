class laptop:
    storage_type="ssd"
    def __init__(self,ram,storage):
        self.ram=ram
        self.storage=storage

    def get_info(self): #instance method
        print(f"laptop has {self.ram}  & {self.storage} & {self.storage_type}")

    @classmethod
    def get_storage(cls):
        print(f"storage type = {cls.storage_type}")

    @staticmethod
    def cal_discount(price,discount):
        final_price=price-(discount*price/100)
        print(final_price)
    
l1=laptop("16gb","512gb")
l1.get_storage()
laptop.get_storage()
l1.cal_discount(40_000,10)