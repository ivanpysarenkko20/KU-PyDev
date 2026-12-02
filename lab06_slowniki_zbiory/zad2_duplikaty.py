# Lab 06 – Zadanie 2 (★): Usuwanie duplikatów
#
# Program wczytuje słowa oddzielone spacjami i wypisuje DOKŁADNIE
# (dla danych  a b a c b a):
#     Bez duplikatów: a b c                   <- kolejność pierwszych wystąpień
#     Usunięto: 3                             <- ile słów odrzucono
#     Unikalne (alfabetycznie): a b c         <- zbiór (set) posortowany
#
# Wskazówka: do pilnowania „czy już widziałem to słowo” użyj zbioru seen = set().
# Sprawdzanie  x in seen  w zbiorze jest dużo szybsze niż w liście.

# TODO: Twój kod poniżej
words = input().split()

seen = set()
result = []

for w in words:
    if w not in seen:
        seen.add(w)
        result.append(w)

print("Bez duplikatów:", " ".join(result))
print("Usunięto:", len(words) - len(result))
print("Unikalne (alfabetycznie):", " ".join(sorted(seen)))