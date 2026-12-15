from datetime import datetime

class Book:
    # Class atributlari
    book_count = 0

    def __init__(self, title, author, year):

        if not title.strip():
            raise ValueError("Kitob nomi bo'sh bo'lmasligi kerak!")

        if not author.strip():
            raise ValueError("Muallif nomi bo'sh bo'lmasligi kerak!")

        if not self.is_valid_year(year):
            raise ValueError("Kitob yili noto'g'ri!")

        self.title = title.strip()
        self.author = author.strip()
        self.year = year

        # Private atributlar
        self.__book_id = self.generate_id()
        self.__is_available = True

        Book.book_count += 1

    # Kitob ID yaratish
    @classmethod
    def generate_id(cls):
        return f"B{cls.book_count + 1:04d}"

    # Kitob yilini tekshirish
    @staticmethod
    def is_valid_year(year):
        return (
            isinstance(year, int)
            and not isinstance(year, bool)
            and 0 < year <= datetime.now().year
        )

    # ID ni olish
    def get_book_id(self):
        return self.__book_id

    # Kitob holatini olish
    def get_availability(self):
        return self.__is_available

    # Kitobni ijaraga berish
    def borrow(self):
        if not self.__is_available:
            print("Bu kitob hozir mavjud emas!")
            return False

        self.__is_available = False
        print("Kitob muvaffaqiyatli ijaraga berildi!")
        return True

    # Kitobni qaytarish
    def return_book(self):
        if self.__is_available:
            print("Bu kitob allaqachon kutubxonada!")
            return False

        self.__is_available = True
        print("Kitob muvaffaqiyatli qaytarildi!")
        return True

    # Getter: kitob nomi
    def get_title(self):
        return self.title

    # Setter: kitob nomi
    def set_title(self, new_title):
        if isinstance(new_title, str) and new_title.strip():
            self.title = new_title.strip()
            return True

        print("Kitob nomi noto'g'ri!")
        return False

    # Maxsus metod
    def __str__(self):
        status = "Mavjud" if self.__is_available else "Ijarada"

        return (
            f"ID: {self.__book_id}\n"
            f"Nomi: {self.title}\n"
            f"Muallif: {self.author}\n"
            f"Yili: {self.year}\n"
            f"Holati: {status}"
        )

    # Maxsus metod
    def __repr__(self):
        return (
            f"Book(title={self.title!r}, "
            f"author={self.author!r}, "
            f"year={self.year})"
        )
