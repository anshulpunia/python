class library:
    def __init__(self):
        self.nobooks = 0
        self.books = []

    def addbooks(self, book):
        self.books.append(book)
        self.nobooks = len(self.books)

    def showinfo(self):
        print(f"the library has {self.nobooks} books. The books are:")
        for book in self.books:
            print(book)


l1 = library()  # Added () to create an object
l1.addbooks("sd")  # Call on l1, not library
l1.addbooks("anshul")
l1.addbooks("kyl")
l1.showinfo()  # Show the result
