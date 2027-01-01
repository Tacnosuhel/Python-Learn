class LibraryItem:
  def __init__(self,id,title,holder="free"):
    self.id=id
    self.title=title
    self.holder=holder

  def info(self):
    print(f"\nItem id = {self.id} | Item Title = {self.title} | Item Holder = {self.holder} ")

  def can_borrow(self):
    return True

class Book(LibraryItem):
  def __init__(self,id,title,author,copies,holder="free"):
    super().__init__(id,title,holder)
    self.author=author
    self.copies=copies

  def info(self):
    print(f"\nItem id = {self.id} | Item Title = {self.title} | Item Holder = {self.holder} | Item Author = {self.author} | Item Copies = {self.copies} ")

class Magazine(LibraryItem):
  def __init__(self,id,title,issue_number,holder="free"):
    super().__init__(id,title,holder)
    self.issue_number=issue_number

  def info(self):
    print(f"\nItem id = {self.id} | Item Title = {self.title} | Item Holder = {self.holder} | Item issue_number = {self.issue_number} ")

class ReferenceBook(LibraryItem):
  # __init__(self,id,title,holder="free") no need to call again its similar 

  def info(self):
    print(f"\nItem id = {self.id} | Item Title = {self.title} | Reference only | Item Holder = {self.holder} ")
    
  def can_borrow(self):
    return False

class Member(LibraryItem):
  items_list:list=[]
  def __init__(self,id,name,limit:int=3):
    self.id=id
    self.name=name

  def show(self):
    print(f"\nMember id = {self.id} | Member Name = {self.name} | Member Total Items = {len(self.items_list)}")

  def total_items(self):
    print(f"\nTotal Items = {len(self.items_list)}")

  def take_items(self):
    if len(self.items_list) <3:
      print("\nYou can Take more Items")
    else:
      print("\nYour Limit Is Cross , So you can not take more Items ")

  def add_items(self):
    if self.can_borrow:
      self.items_list.append()




obj1=Book("b101","Half Blood Prince","Snap",5)
obj2=Magazine("m101","Half Blood Prince",105)
obj3=ReferenceBook("r101","Half Blood Prince")

obj1.info()
obj2.info()
obj3.info()
print(obj1.can_borrow(), obj2.can_borrow(), obj3.can_borrow())

