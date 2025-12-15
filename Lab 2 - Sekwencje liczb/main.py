numbers = list(map(int, input("Podaj liczby oddzielone spacją: ").strip().split(" ")))
# W jednej linijce wczytujemy liczby z wejścia,
# pozbywamy się zbędnych białych znaków funkcją strip(),
# funkcją split(" ") oddzielamy od siebie liczby,
# za pomocą funkcji map() konwertujemy na liczby całkowite,
# a następnie funkcją list() przekazujemy do zmiennej w postaci listy

number_count = len(numbers)
# Funkcją len() przekazujemy do zmiennej ilość liczb w naszej liście
number_sum = sum(numbers)
# Funkcją sum() sumujemy nasze liczby
average = number_sum / number_count
# Obliczamy średnią

positive = 0
negative = 0
zeros = 0
# Definiujemy zmienne do zliczania liczb dodatnich, ujemnych oraz zer

for number in numbers:
    # Dla każdej liczby na liście liczb
    if number > 0:
        # Jeśli liczba jest większa niż 0
        positive = positive + 1
        # Zwiększamy licznik liczb dodatnich
    if number < 0:
        # Jeśli liczba jest mniejsza niż 0
        negative = negative + 1
        # Zwiększamy licznik liczb ujemnych
    if number == 0:
        # Jeśli liczba jest równa zero
        zeros = zeros + 1
        # Zwiększamy licznik zer

max = max(numbers)
# Za pomocą funkcji max() zapisujemy w zmiennej maksimum spośród liczb z listy
min = min(numbers)
# Za pomocą funkcji min() zapisujemy w zmiennej minimum spośród liczb z listy

print(f"Wprowadzono {number_count} liczb.\nIch suma wynosi: {number_sum}\nŚrednia: {average}\nDodatnich: {positive}\nUjemnych: {negative}\nZer:{zeros}\nMaksimum: {max}\nMinimum: {min}")
# Kierujemy nasze wyniki na wyjście

