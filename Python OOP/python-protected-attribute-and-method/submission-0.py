class Account:
    def __init__(self, title:str, balance:int):
        self.title = title
        self._balance = balance
    
    def _display_balance(self):
        pass

    def display_balance(self):
        print(f"Balance: ${self._balance}")

# Do not modify the code below this line
account = Account("John", 1000)
account.display_balance()
