
from library import Library
from book import Book


# Kutubxona obyektini yaratish
library = Library("Nukus markaziy kutubxonasi")


# Menyu
def show_menu():

    print("\n" + "=" * 40)
    print("       KUTUBXONA BOSHQARUV TIZIMI")
    print("=" * 40)

    print("1. Yangi kitob qo'shish")
    print("2. Barcha kitoblarni ko'rish")
    print("3. Kitob qidirish")
    print("4. Kitobni ijaraga berish")
    print("5. Kitobni qaytarish")
    print("6. Mavjud kitoblarni ko'rish")
    print("7. Kitob haqida ma'lumot")
    print("8. Kitobni o'chirish")
    print("9. Kutubxona ma'lumotlari")
    print("0. Chiqish")

    print("=" * 40)


# Son kiritish funksiyasi
def get_number(message):

    try:
        return int(input(message))

    except ValueError:
        print("Xatolik! Butun son kiriting.")
        return None


# Asosiy dastur
while True:

    show_menu()

    choice = input("Tanlang: ").strip()

    # 1. Yangi kitob qo'shish
    if choice == "1":

        title = input("Kitob nomi: ")
        author = input("Muallif: ")

        year = get_number("Nashr yili: ")

        if year is not None:

            try:
                book = Book(title, author, year)
                library.add_book(book)

            except ValueError as error:
                print("Xatolik:", error)

    # 2. Barcha kitoblarni ko'rish
    elif choice == "2":

        library.show_books()

    # 3. Kitob qidirish
    elif choice == "3":

        keyword = input("Kitob nomi yoki muallif: ")

        library.search_book(keyword)

    # 4. Kitobni ijaraga berish
    elif choice == "4":

        book_id = input("Kitob ID raqami: ").strip()

        library.borrow_book(book_id)

    # 5. Kitobni qaytarish
    elif choice == "5":

        book_id = input("Kitob ID raqami: ").strip()

        library.return_book(book_id)

    # 6. Mavjud kitoblar
    elif choice == "6":

        library.show_available_books()

    # 7. Kitob haqida ma'lumot
    elif choice == "7":

        book_id = input("Kitob ID raqami: ").strip()

        book = library.find_book(book_id)

        if book:
            print("\n")
            print(book)

        else:
            print("Kitob topilmadi!")

    # 8. Kitobni o'chirish
    elif choice == "8":

        book_id = input("Kitob ID raqami: ").strip()

        library.remove_book(book_id)

    # 9. Kutubxona ma'lumotlari
    elif choice == "9":

        print(library)

    # 0. Dasturdan chiqish
    elif choice == "0":

        print("Kutubxona tizimidan chiqdingiz!")
        break

    else:

        print("Noto'g'ri tanlov! Qaytadan urinib ko'ring.")
