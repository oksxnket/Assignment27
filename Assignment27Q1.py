
class BookStore:
    #Class Variable
    NoOfBooks = 0

    #Instance Variables
    def __init__(self, Name, Author):

        self.Name = Name
        self.Auther = Author
        BookStore.NoOfBooks = BookStore.NoOfBooks + 1

    def Display(self):
        print(f"{self.Name} By {self.Auther} . No of Books {BookStore.NoOfBooks}")

obj1 = BookStore("Linux System Programming", "Robert Love")
obj1.Display()

obj2 = BookStore("C Programming ", "Dennis Ritchie")
obj2.Display()
