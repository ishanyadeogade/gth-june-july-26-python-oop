
"""
 WAP to create class name as Book with field id,name and price of the book and create 5 objects of book class and create list of objects and display it.

"""
class Book:
    def set_book(self,book_id,book_name,book_price):
        self.book_id=book_id
        self.book_name=book_name
        self.book_price=book_price
    
    def show_book(self):
        print(self.book_id,self.book_name,self.book_price)
    
book1 = Book()
book1.set_book(1,"Let Us C",300)

book2 = Book()
book2.set_book(2,"Java Black Book",400)

book3 = Book()
book3.set_book(3,"Python For Dumies",500)

book_list = [book1,book2,book3]

for book in book_list:
    book.show_book()
    
"""
1 Let Us C 300
2 Java Black Book 400
3 Python For Dumies 500
"""

    