# Lab 06 – Zadanie 5 (☆, dodatkowe): Wspólni znajomi
#
# Dwie linie: znajomi pierwszej i drugiej osoby (imiona oddzielone spacjami).
# Wypisz posortowane alfabetycznie, imiona po przecinku:
#     Wspólni: Ewa, Jan                        <- część wspólna (intersection, &)
#     Wszyscy: Ala, Ewa, Jan, Ola, Piotr       <- suma (union, |)
#     Tylko pierwszej osoby: Ala, Ola          <- różnica (difference, -)
#     Tylko jednej z osób: Ala, Ola, Piotr     <- różnica symetryczna (^)

# TODO: Twój kod poniżej
a = set(input().split())
b = set(input().split())

print("Wspólni:", ", ".join(sorted(a & b)))
print("Wszyscy:", ", ".join(sorted(a | b)))
print("Tylko pierwszej osoby:", ", ".join(sorted(a - b)))
print("Tylko jednej z osób:", ", ".join(sorted(a ^ b)))