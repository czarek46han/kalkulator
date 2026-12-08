# Kalkulator z wykorzystaniem odwróconej notacji polskiej (ONP)
# Program nie używa eval(), exec() ani żadnych importów.

DZIALANIA = ["+", "-", "*", "/"]
CYFRY = "0123456789."


def priorytet(dzialanie):
    # * i / liczymy przed + i -
    if dzialanie == "*" or dzialanie == "/":
        return 2
    return 1


def sprawdz_liczbe(liczba):
    # usuwamy minus, żeby sprawdzić samą liczbę
    sama_liczba = liczba.replace("-", "")
    if sama_liczba == "" or sama_liczba == ".":
        raise ValueError("Minus może stać tylko bezpośrednio przed liczbą.")
    if sama_liczba.count(".") > 1:
        raise ValueError("Błędna liczba: " + liczba)
    return liczba


def podziel_na_elementy(tekst):
    # Zamienia tekst na listę elementów: liczby, działania i nawiasy
    elementy = []
    i = 0
    while i < len(tekst):
        znak = tekst[i]

        if znak == " ":
            i += 1

        # minus jest znakiem liczby ujemnej, gdy jest na początku,
        # po innym działaniu albo po nawiasie otwierającym
        elif znak in CYFRY or (znak == "-" and (len(elementy) == 0 or elementy[-1] in DZIALANIA or elementy[-1] == "(")):
            liczba = ""
            if znak == "-":
                liczba = "-"
                i += 1
            # wczytujemy kolejne cyfry (i kropkę) tworzące liczbę
            while i < len(tekst) and tekst[i] in CYFRY:
                liczba = liczba + tekst[i]
                i += 1
            elementy.append(sprawdz_liczbe(liczba))

        elif znak in DZIALANIA or znak == "(" or znak == ")":
            elementy.append(znak)
            i += 1

        else:
            raise ValueError("Niedozwolony znak: " + znak)
    return elementy


def sprawdz_wyrazenie(elementy):
    # Sprawdza nawiasy oraz to, czy liczby i działania stoją we właściwej kolejności
    if len(elementy) == 0:
        raise ValueError("Nie podano wyrażenia.")

    licznik_nawiasow = 0
    oczekuje_liczby = True  # na początku musi być liczba albo "("

    for element in elementy:
        if element == "(":
            if not oczekuje_liczby:
                raise ValueError("Brakuje działania przed nawiasem.")
            licznik_nawiasow += 1
        elif element == ")":
            if oczekuje_liczby:
                raise ValueError("Błędne wyrażenie: brakuje liczby przed ')'.")
            licznik_nawiasow -= 1
            if licznik_nawiasow < 0:
                raise ValueError("Nieprawidłowe nawiasy: za dużo ')'.")
        elif element in DZIALANIA:
            if oczekuje_liczby:
                raise ValueError("Błędne wyrażenie: działanie " + element + " w złym miejscu.")
            oczekuje_liczby = True
        else:  # liczba
            if not oczekuje_liczby:
                raise ValueError("Brakuje działania między liczbami.")
            oczekuje_liczby = False

    if licznik_nawiasow != 0:
        raise ValueError("Nieprawidłowe nawiasy: nie każdy '(' został zamknięty.")
    if oczekuje_liczby:
        raise ValueError("Wyrażenie nie może kończyć się działaniem.")


def na_onp(elementy):
    # Zamienia zwykłe wyrażenie na ONP (algorytm stacji rozrządowej)
    wynik = []  # tu zapisujemy wyrażenie w ONP
    stos = []   # na stosie trzymamy działania i nawiasy

    for element in elementy:
        if element in DZIALANIA:
            # zdejmujemy ze stosu działania o większym lub równym priorytecie
            while len(stos) > 0 and stos[-1] != "(" and priorytet(stos[-1]) >= priorytet(element):
                wynik.append(stos.pop())
            stos.append(element)
        elif element == "(":
            stos.append(element)
        elif element == ")":
            # przenosimy działania do wyniku aż do znalezienia "("
            while stos[-1] != "(":
                wynik.append(stos.pop())
            stos.pop()  # usuwamy "(" ze stosu
        else:
            wynik.append(element)  # liczby od razu trafiają do wyniku

    # na koniec przenosimy wszystko, co zostało na stosie
    while len(stos) > 0:
        wynik.append(stos.pop())
    return wynik


def oblicz_onp(onp):
    # Oblicza wartość wyrażenia zapisanego w ONP
    stos = []
    for element in onp:
        if element in DZIALANIA:
            b = stos.pop()  # drugi składnik (zdejmowany jako pierwszy)
            a = stos.pop()  # pierwszy składnik
            if element == "+":
                stos.append(a + b)
            elif element == "-":
                stos.append(a - b)
            elif element == "*":
                stos.append(a * b)
            else:
                if b == 0:
                    raise ValueError("Dzielenie przez zero!")
                stos.append(a / b)
        else:
            stos.append(float(element))
    return stos[0]


def formatuj_wynik(wynik):
    wynik = round(wynik, 10)  # usuwa drobne błędy zaokrągleń
    if wynik == int(wynik):
        return str(int(wynik))  # 14.0 pokazujemy jako 14
    return str(wynik)


def main():
    print("Kalkulator ONP (wpisz 'koniec', aby zakończyć)")
    while True:
        tekst = input("Podaj wyrażenie: ")
        if tekst.strip().lower() == "koniec":
            break
        try:
            elementy = podziel_na_elementy(tekst)
            sprawdz_wyrazenie(elementy)
            onp = na_onp(elementy)
            wynik = oblicz_onp(onp)
            print("Postać ONP:", " ".join(onp))
            print("Wynik:", formatuj_wynik(wynik))
        except ValueError as blad:
            print("Błąd:", blad)
        print()


main()