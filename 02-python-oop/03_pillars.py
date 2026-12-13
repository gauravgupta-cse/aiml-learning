class bankaccount:
    def __init__(self,name,balance):
        self.name=name
        self.__balance=balance #

    def get_balance(self):#getters
        print(f"the balance is {self.__balance}")

    def set_balance(self,newbalance): #setters
        self.__balance=newbalance
acc1=bankaccount("bob",2000)
acc1.get_balance()
print(acc1.name,acc1.get_balance())