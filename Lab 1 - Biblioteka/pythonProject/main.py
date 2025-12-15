import os
from library import Library, Book

def main():
    library = Library()
    # Tworzymy obiekt klasy Library

    while True:
        # Pętla naszego menu

        print("LIBRARY\nMENU:")
        print("1. ADD BOOK")
        print("2. LIST ALL BOOKS")
        print("3. BORROW BOOK")
        print("4. RETURN BOOK")
        print("5. LIST BOOKS BY AUTHOR")
        print("6. LIST BOOKS BY TITLE")
        print("0. EXIT")

        choice = input("CHOOSE OPTION: ")

        if choice == "1":
            #Tworzymy wpis w liście, podając tytuł, autora oraz rok wydania książki
            title = input("Title: ")
            author = input("Author: ")
            year = input("Release year: ")
            new_book = Book(title, author, year, is_available=True) # Zapisujemy nowo utworzoną książkę do zmiennej
            library.add_book(new_book) # Wywołujemy funkcję naszej biblioteki odpowiedzialną za dodanie nowej książki do listy książek
            print("Book added successfully.\n") # Komunikat informujący użytkownika o pomyślnym dodaniu książki

        elif choice == "2":
            # Wypisujemy wszystkie książki
            library.list_books()

        elif choice == "3":
            library.list_books()
            # Wypisujemy wszystkie książki
            while True:
                index = int(input("Choose book number: "))-1
                # Wybieramy książkę z listy podając jej indeks
                if 0 <= index < len(library.books):
                    # Kończymy pętlę jedynie wtedy, kiedy podamy prawidłowy indeks
                    break

            library.borrow_book(index)

        elif choice == "4":
            library.list_books()
            # Wypisujemy wszystkie książki
            while True:
                index = int(input("Choose book number: ")) - 1
                # Wybieramy książkę z listy podając jej indeks
                if 0 <= index < len(library.books):
                    # Kończymy pętlę jedynie wtedy, kiedy podamy prawidłowy indeks
                    break

            library.return_book(index)
            # Zwracamy książkę o danym indeksie

        elif choice == "5":
            while True:
                phrase = input("Enter author: ") # Wczytujemy autora
                library.list_by_author(phrase) # Wywołujemy funkcję biblioteki służącą do wymieniania książek, których pole z informacją o autorze zawiera szukaną frazę
                exit = input("Try again? [Y/N]: ") # Pytamy użytkownika, czy chce wyszukać ponownie
                if exit.lower() == "n":
                    # Jeśli nie, to przerywamy pętlę
                    break


        elif choice == "6":
            while True:
                phrase = input("Enter title: ") # Wczytujemy tytuł
                library.list_by_title(phrase) # Wywołujemy funkcję biblioteki służącą do wymieniania książek, których pole z informacją o tytule zawiera szukaną frazę
                exit = input("Try again? [Y/N]: ")# Pytamy użytkownika, czy chce wyszukać ponownie
                if exit.lower() == "n":
                    # Jeśli nie, to przerywamy pętlę
                    break

        elif choice == "0":
            # Przerywamy program, jeśli wybrano pole EXIT
            break

        else:
            # Jeśli nie wybrano żadnej z opcji, informujemy o tym użytkownika i każemy mu wybrać ponownie
            print("Invalid choice. Try again.\n")

if __name__ == "__main__":
    main()
