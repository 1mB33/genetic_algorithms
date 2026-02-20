import random


# Odwraca 'ile' bitow w 'liczba'
# O (1)
def odwroc_bity(liczba, ile):
    return ~liczba & ((1 << ile) - 1)   # O(1)


# Tworzy genotyp przez losowanie 0 lub 1 dla kazdego miejsca w tablicy
# O(dlugosc) -> O(ilosc_przedmiotow)
def stworz_genotyp(dlugosc):
    return [random.randint(0, 1) for _i in range(dlugosc)]  # O(dlugosc)


# O(1)
def mutuj(genotyp):
    if len(genotyp) <= 0:
        return genotyp

    # Losujemy index w genotypie
    i = random.randint(0, len(genotyp) - 1)     # O(1)

    # Odwraca ostatni bit w genotypie, czyli 0 na 1, 1 na 0
    genotyp[i] = odwroc_bity(genotyp[i], 1)     # O(1)


# O(len(genotypA)) -> O(ilosc_przedmiotow)
def krzyzuj(genotypA, genotypB):
    if len(genotypA) <= 0:
        return []

    # Losujemy index wedlug ktorego bedziemy krzyzowac
    rand_i = random.randint(0, len(genotypA) - 1)    # O(1)
    # laczymy polowke genotypA z polowka genotypB, rozdzielajac je,
    # wedlug indeksu, ktory przed chwila losowalismy
    r = [0.0] * len(genotypA)   # O(1)
    for i in range(0, len(genotypA)):   # O(len(genotypA))
        if (i >= rand_i):
            r[i] = genotypB[i]
        else:
            r[i] = genotypA[i]

    return r


# O(len(genotyp)) -> O(ilosc_przedmiotow)
def ocen(genotyp, przedmioty, wielkosc_plecaka):
    # lista kluczy w przedmioty, ktora bedziemy uzywac pomocniczo do iteracij,
    # poniewaz w strukturach dict, ktora jest przedmioty, nie mozna iterowac
    # przez index, ktory jest liczba
    k = list(przedmioty.keys())

    # liczyc sume wag i wartosci

    # Jesli genotyp 'zawiera' przedmiot w sobie, jego waga i wartosc jest
    # mnozona przez 1 i dodana do wynike, w innym przypadku, przedmiot jest
    # mnozony przez 0, wiec przedmiot nie znajdzie sie w sumie wag i wartosci
    suma_wag = 0
    suma_wartosci = 0
    for i in range(0, len(genotyp)):       # O(wielkosc_genotypu)
        suma_wag += genotyp[i] * przedmioty[k[i]]["waga"]
        suma_wartosci += genotyp[i] * przedmioty[k[i]]["wartosc"]

    # jesli waga przekroczyla dozwolony zakres zwracamy zero, jako kara
    if suma_wag > wielkosc_plecaka:
        return 0

    # mala nagroda za nie przekroczenie wartosci
    # bo moze znalezc sie przypadek w ktorym nic nie bedzie mozna zmiescic
    # do plecaka
    suma_wartosci += 1

    # jako ocene genotypu zwracamy sume wartosci
    return suma_wartosci


def znajdz_rozwiazanie_alg_genetycznym(
        wielkosc_populacji,
        ilosc_generacji,
        przedmioty,
        wielkosc_plecaka):
    ilosc_przedmiotow = len(przedmioty)

    # tworzymy poczatkowa populacje genow
    populacja = [stworz_genotyp(ilosc_przedmiotow) for _i in range(0, wielkosc_populacji)]  # O(wielkosc_populacji * ilosc_przedmiotow)

    s = [populacja[0]] * wielkosc_populacji
    # razem, caly for, O(ilosc_generacji * wielkosc_populacji * (log(wielkosc_populacji) + ilosc_przedmiotow))
    for _i in range(0, ilosc_generacji):  # O(ilosc_generacji)
        # Obliczamy punktacje dla kazdego genotypu
        # Wybieramy lepsiejsze genotypy, przez sortowanie wynikow,
        # na poczatku znajda sie genotypy z leszymi wynikami,
        # tzw metoda rankingowa
        s = sorted(populacja, key=lambda i: ocen(i, przedmioty, wielkosc_plecaka), reverse=True) # O(wielkosc_populacji log wielkosc_populacji) w srednim wypadku dla algorytmu sortujacego w pythone,
        # razem z ocena, O(wielkosc_populacji * log(wielkosc_populacji) + wielkosc_populacji * ilosc_przedmiotow) ->
        # O(wielkosc_populacji * (log(wielkosc_populacji) + ilosc_przedmiotow)

        # Tworzymy nowa populacje,
        # czyli nastepna generacje
        nowa_populacja = []
        # razem, caly blok for, O((wielkosc_populacji / 2) * ilosc_przedmiotow) -> O(wielkosc_populacji * ilosc_przedmiotow)
        for i in range(0, wielkosc_populacji, 2):  # O(wielkosc_populacji / 2)
            # Jesli wielkosc_populacji nie jest podzielna przez 2,
            # i zostanie nam jeszcze jeden element, wtedy po prostu go dodajemy
            if i + 1 >= wielkosc_populacji:
                nowa_populacja.append(s[i])
                break

            # Przypisujemy rodzicow
            p1, p2 = s[i], s[i + 1]
            # Krzyzujemy
            c1 = krzyzuj(p1, p2)    # O(ilosc_przedmiotow)
            c2 = krzyzuj(p2, p1)    # O(ilosc_przedmiotow)

            # Losujemy czy nastapi mutacja wedlug ustalonych prawdopodobienstw
            if random.random() < 0.05:
                mutuj(c1)
            if random.random() < 0.07:
                mutuj(c2)

            # Dodajemy do nowej populacji nasze nowe genotypy
            nowa_populacja.append(c1)
            nowa_populacja.append(c2)

        populacja = nowa_populacja

    # Przeprowadzamy ostatnia ocene
    s = sorted(populacja, key=lambda i: ocen(i, przedmioty, wielkosc_plecaka), reverse=True)
    # Zwracamy kandydata z najlepszym wynikiem
    return s[0]


ilosc_populacji = int(input("Podaj ilosc populacji "))
ilosc_generacji = int(input("Podaj ilosc generacji "))

ilosc_przedmiotow = int(input("Podaj ilosc przedmiotow "))
wielkosc_plecaka = int(input("Podaj wielkosc plecaka "))

przedmioty = {}
for _i in range(0, ilosc_przedmiotow):  # O(ilosc_przedmiotow)
    nazwa = input("Podaj nazwe przedmiotu ")
    wartosc = int(input("Podaj wartosc przedmiotu "))
    waga = int(input("Podaj wage przedmiotu "))

    przedmioty.update({nazwa: {"waga": waga, "wartosc": wartosc}})

# O(ilosc_generacji * wielkosc_populacji * (log(wielkosc_populacji) + ilosc_przedmiotow)) dla znajdz_rozwiazanie_alg_genetycznym()
r = znajdz_rozwiazanie_alg_genetycznym(ilosc_populacji, ilosc_generacji, przedmioty, wielkosc_plecaka)

print("W plecaku znalazlo sie:")
k = list(przedmioty.keys())
for i in range(0, ilosc_przedmiotow):   # O(ilosc_przedmiotow)
    if (r[i] == 0):
        continue

    nazwa = k[i]
    waga = przedmioty[k[i]]["waga"]
    wartosc = przedmioty[k[i]]["wartosc"]

    print(f"{nazwa}: o wadze {waga} i wartosci {wartosc}")
