class BookShelf:
    def __init__(self):
        self.books = []

    def add_book(self, title, author, status="Хочу прочитать"):
        self.books.append({"title": title, "author": author, "status": status})

    def show_books(self):
        for book in self.books:
            print(f"{book['title']} ({book['author']}) — {book['status']}")

shelf = BookShelf()
shelf.add_book("Мастер и Маргарита", "М. А. Булгаков", "Прочитано")
shelf.show_books()
