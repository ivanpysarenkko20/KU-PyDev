"""Lab 10 – Zadanie 2 (★): Aplikacja korzystająca z własnego pakietu.

Zaimportuj funkcje z pakietu geometria (spróbuj różnych stylów importu!):
    import geometria
    from geometria import plaskie
    from geometria.plaskie import circle_area
"""

from geometria.plaskie import circle_area, rectangle_area, triangle_area

def total_area(shapes):
    """Suma pól figur z listy krotek:
        ("koło", r)
        ("prostokąt", a, b)
        ("trójkąt", a, b, c)
    Nieznane figury pomija.
    """
    total = 0.0
    for shape in shapes:
        name, *args = shape
        if name == "koło":
            total += circle_area(*args)
        elif name == "prostokąt":
            total += rectangle_area(*args)
        elif name == "trójkąt":
            total += triangle_area(*args)
    return total




if __name__ == "__main__":
    print(f"{total_area([('koło', 1), ('prostokąt', 2, 3)]):.2f}")
