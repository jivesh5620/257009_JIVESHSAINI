
#generate a book system code which book is selected shown on terminal

def book_info():
    list = {
        1: "1984 by George Orwell",
        2: "Flamingo",
        3: "The Alchemist by Paulo Coelho",
        4: "The Hobbit by J.R.R. Tolkien",
        5: "Vistas"
    }

    number  = int(input("Enter The Book Number To Check: "))

    if number in list:
        print("..................Data Aviable ............")
        print(f"Book Number {number} is {list[number]}")
    else:
        print("Book Details Not Found")
        print

book_info()            