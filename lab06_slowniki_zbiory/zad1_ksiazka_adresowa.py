# Lab 06 – Zadanie 1 (★): Książka adresowa
#
# Kontakty trzymaj w SŁOWNIKU: imię -> numer telefonu.
#
# Polecenia (każde w osobnej linii):
#     dodaj <imię> <telefon>  – dodaje albo nadpisuje kontakt, "Zapisano <imię>"
#     szukaj <imię>           – wypisuje numer albo "Brak kontaktu"
#     usuń <imię>             – usuwa kontakt albo "Brak kontaktu"
#     lista                   – wszystkie kontakty ALFABETYCZNIE, każdy w linii:  Adam: 500600700
#     koniec
#
# Wskazówki: contacts.get(name), del contacts[name], sorted(contacts.items())

contacts = {}

# TODO: Twój kod poniżej

while True:
    line = input().strip()
    if not line:
        continue

    parts = line.split()
    cmd = parts[0]

    if cmd == "koniec":
        break

    elif cmd == "dodaj":
        name = parts[1]
        phone = parts[2]
        contacts[name] = phone
        print(f"Zapisano {name}")

    elif cmd == "szukaj":
        name = parts[1]
        phone = contacts.get(name)
        if phone is None:
            print("Brak kontaktu")
        else:
            print(phone)

    elif cmd == "usuń":
        name = parts[1]
        if name in contacts:
            del contacts[name]
        else:
            print("Brak kontaktu")

    elif cmd == "lista":
        for name, phone in sorted(contacts.items()):
            print(f"{name}: {phone}") 