books = []
issued_books = set()

def add_book():
    title = input("Title: ")
    author = input("Author: ")
    books.append({"title": title, "author": author, "available": True})
    print("Book Added!")

def show_books():
    for b in books:
        status = "Available" if b["available"] else "Issued"
        print(b["title"], "-", b["author"], "-", status)

def issue_book():
    title = input("Which book to issue? ")
    for b in books:
        if b["title"] == title and b["available"]:
            b["available"] = False
            issued_books.add(title)
            print("Issued Successfully")
            return
    print("Book Not Available")
def return_book():
    title = input("Which book to return? ")
    for b in books:
        if b["title"] == title:
            b["available"] = True
            print("Returned Successfully")
            return
    print("Book Not Found")

def total_books():
    print(f"Total: {len(books)}, Issued: {len(issued_books)}")

while True:
    print("\n1.Add 2.Show 3.Issue 4.Return 5.Count 6.Exit")
    ch = input("Enter: ")
    if ch == "1": add_book()
    elif ch == "2": show_books()
    elif ch == "3": issue_book()
    elif ch == "4": return_book()
    elif ch == "5": total_books()
    elif ch == "6": break