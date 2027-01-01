# Attributes ki tarah methods bhi _ aur __ se define kar sakte hain.

class BankAccount:
  def __init__(self):
    self.balance=1000

  def _show(self): # protected
    print(f"Total Amount is {self.balance}\n")

  def __update_balance(self,bal): # private
    self.balance+=bal

  def deposit(self,bal): # public
    if bal >0 :
      self.__update_balance(bal)
      self._show()
    else:
      print("Invalid Account")

obj=BankAccount()
obj._show() # its work because object can use protected
# obj.__update_balance(100) # its not work directly because its a private
obj.deposit(100) # its work because its a public 