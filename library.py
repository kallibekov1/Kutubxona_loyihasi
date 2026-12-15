
from book import Book


class Library:

    def __init__(self, name):
        self.name = name

        # Kitoblarni saqlash uchun dictionary
        self.__books = {}

    # Kitob qo'shish
    def add_book(self, book):

        if not isinstance(book, Book):
            print("Faqat Book obyektini qo'shish mumkin!")
            return False

        book_id = book.get_book_id()

        if book_id in self.__books:
            print("Bu kitob allaqachon mavjud!")
            return False

        self.__books[book_id] = book

        print("Kitob kutubxonaga qo'shildi!")
        return True

    # Barcha kitoblarni ko'rish
    def show_books(self):

        if not self.__books:
            print("Kutubxonada kitoblar mavjud emas!")
            return

        for book in self.__books.values():
            print("-" * 40)
            print(book)

    # Kitobni ID orqali topish
    def find_book(self, book_id):
        return self.__books.get(book_id)

    # Kitobni nomi orqali qidirish
    def search_book(self, keyword):

        found = False

        for book in self.__books.values():

            if (
                keyword.casefold() in book.title.casefold()
                or keyword.casefold() in book.author.casefold()
            ):
                print("-" * 40)
                print(book)
                found = True

        if not found:
            print("Kitob topilmadi!")

    # Kitobni ijaraga berish
    def borrow_book(self, book_id):

        book = self.find_book(book_id)

        if book is None:
            print("Kitob topilmadi!")
            return False

        return book.borrow()

    # Kitobni qaytarish
    def return_book(self, book_id):

        book = self.find_book(book_id)

        if book is None:
            print("Kitob topilmadi!")
            return False

        return book.return_book()

    # Faqat mavjud kitoblarni ko'rish
    def show_available_books(self):

        found = False

        for book in self.__books.values():

            if book.get_availability():
                print("-" * 40)
                print(book)
                found = True

        if not found:
            print("Hozir mavjud kitoblar yo'q!")

    # Kitobni o'chirish
    def remove_book(self, book_id):

        book = self.find_book(book_id)

        if book is None:
            print("Kitob topilmadi!")
            return False

        if not book.get_availability():
            print("Ijaradagi kitobni o'chirib bo'lmaydi!")
            return False

        del self.__books[book_id]

        print("Kitob kutubxonadan o'chirildi!")
        return True

    # Kitoblar sonini aniqlash
    def __len__(self):
        return len(self.__books)

    # Class metodi
    @classmethod
    def create_default(cls):
        return cls("Markaziy kutubxona")

    # Maxsus metod
    def __str__(self):
        return (
            f"Kutubxona: {self.name}\n"
            f"Jami kitoblar: {len(self)}"
        )
