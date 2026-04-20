from abc import ABC, abstractmethod
class ATM:
    @abstractmethod
    def autheniticate(self):
        pass
    @abstractmethod
    def withdraw(self,amount):
        pass
class SBIBank(ATM):
    def autheniticate(self):
        super().autheniticate()
        print("SBI: Authentication successful.")
    def withdraw(self, amount):
        super().withdraw(amount)
        print("SBI: withraw successful.")

Customer = SBIBank()
Customer.autheniticate()
Customer.withdraw(5000)