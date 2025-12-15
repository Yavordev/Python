class Book:
    def __init__(self, title, author, year, is_available):
        # Definiujemy pola klasy Książka
        self.title = title
        self.author = author
        self.year = year
        self.is_available = is_available

    def borrow_book(self):
        # Funkcja odpowiedzialna za wypożyczenie konkretnej książki
        if self.is_available == True:
            # Jeśli książka jest dostępna
            self.is_available = False
            # To już nie jest
            print(f"Successfully borrowed book {self.title} by {self.author}.")
            # Komunikat o pomyślnym wypożyczeniu książki
        else:
            # Jeśli książka nie jest dostępna
            print("Error: Book is not available.")
            # Informujemy o tym odpowiednim komunikatem
        return

    def return_book(self):
        # Funkcja odpowiedzialna za zwracanie książki
        if self.is_available == False:
            # Jeśli książka nie jest dostępna
            self.is_available = True
            # To już jest
            print(f"Successfully returned book {self.title} by {self.author}.")
            # Komunikat o pomyślnym zwróceniu książki
        else:
            # Jeśli książka jest dostępna
            print("Error: Book isn't borrowed to begin with.")
            # To znaczy że nie jest wypożyczona, więc nie możemy jej zwrócić - wysyłamy odpowiednią informację na wyjście
        return

class Library:
    def __init__(self):
        # Zawieramy w naszej klasie listę książek
        self.books = []

    def add_book(self, book):
        # Funkcja odpowiedzialna za dodanie książki do listy
        self.books.append(book)
        # Korzystamy z funkcji append() aby rozszerzyć listę książek
        return

    def list_books(self):
        # Funkcja kierująca na wyjście każdą z książek po kolei w odpowiednim formacie
        if len(self.books) == 0:
            # Jeśli lista książek jest pusta
            print("No books available.")
            # Informujemy o tym użytkownika
            return

        for i, book in enumerate(self.books, start=1):
            # Dla każdej książki w naszej liście, z uwzględnieniem indeksu i, którego wartość zaczyna się od 1
            status = "Yes" if book.is_available else "No"
            # Zapisujemy status jej dostępności w zmiennej status
            print(f"{i}. Title: {book.title}, Author: {book.author}, Release year: {book.year}, Available: {status}")
            # I kierujemy jej dane wraz z indeksem na wyjście
        return

    def list_by_author(self, author):
        found = False
        # Definiujemy zmienną zawierającą informację czy wyszukiwana fraza została znaleziona chociaż raz

        if len(self.books) == 0:
            # Sprawdzamy czy lista książek jest pusta
            print("No books available.")
            return

        print(f"Search results for \"{author}\":")

        for i, book in enumerate(self.books, start=1):
            # Dla każdej książki (...)
            status = "Yes" if book.is_available else "No"

            if author.lower() in book.author.lower():
                # Sprawdzamy wystąpienie szukanej frazy w polu zawierającym informację o autorze książki
                print(f"{i}. Title: {book.title}, Author: {book.author}, Release year: {book.year}, Available: {status}")
                if found == False:
                    # Jeśli znaleźliśmy wystąpienie szukanej frazy, zmieniamy stan naszej zmiennej
                    found = True

        if found == False:
            # Jeżeli nie znaleźliśmy żadnego wystąpienia naszej frazy, informujemy o tym
            print("Error: No such book.")

        return

    def list_by_title(self, title):
        found = False
        # Definiujemy zmienną zawierającą informację czy wyszukiwana fraza została znaleziona chociaż raz

        if len(self.books) == 0:
            # Sprawdzamy czy lista książek jest pusta
            print("No books available.")
            return


        print(f"Search results for \"{title}\":")

        for i, book in enumerate(self.books, start=1):
            # Dla każdej książki (...)
            status = "Yes" if book.is_available else "No"
            if title.lower() in book.title.lower():
                # Sprawdzamy wystąpienie szukanej frazy w polu zawierającym informację o tytule książki
                print(f"{i}. Title: {book.title}, Author: {book.author}, Release year: {book.year}, Available: {status}")
                if found == False:
                    # Jeśli znaleźliśmy wystąpienie szukanej frazy, zmieniamy stan naszej zmiennej
                    found = True

        if found == False:
            # Jeżeli nie znaleźliśmy żadnego wystąpienia naszej frazy, informujemy o tym
            print("Error: No such book.")

        return

    def borrow_book(self, index):
        # Funkcja służąca do pożyczenia książki, umożliwia odwołanie się do niej po indeksie
        self.books[index].borrow_book()
        return

    def return_book(self, index):
        # Funkcja służąca do zwrócenia książki, umożliwia odwołanie się do niej po indeksie
        self.books[index].return_book()
        return