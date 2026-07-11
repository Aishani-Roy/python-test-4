class Book:
    def __init__(self,author,title):
        self.title=title
        self.author=author
        self.is_borrowed=False
    def borrow(self):
        self.is_borrowed=True
        print(self.title,"by",self.author," has been borrowed")
    def return_book(self):
        self.is_borrowed=False
        print(self.title,"by",self.author,"has been returned")
obj1=Book("JK Rowling","harry potter")
obj2=Book("Rick Riordan","percy jackson")
obj3=Book("Erin Colfer","artemis fowl") 
obj1.borrow()
obj1.return_book()           
obj2.borrow()
obj2.return_book()
obj3.borrow()
obj3.return_book()