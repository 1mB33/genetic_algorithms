import random


# Oblicza dystans miedzy punktami ze wzoru na dystans
# O(1)
def oblicz_dystans(x1, y1, x2, y2):
    return ((x1 - x2) ** 2 + (y1 - y2) ** 2) ** (1 / 2)


# Tworzy genotyp w taki sposob, zeby w nim nie powtarzaly sie liczby
# O(dlugosc) -> O(ilosc_miast)
def stworz_genotyp(dlugosc):
    # tworzymy pusty genotyp o naszej dlugosci
    return random.sample(range(dlugosc), dlugosc)


# Mutuje genotyp przez zamiane miejscami dwoch liczb
# O(1)
def mutuj(genotyp):
    # Losujemy dwa indexy
    i = random.randint(0, len(genotyp) - 1)
    j = random.randint(0, len(genotyp) - 1)

    # Zamieniamy i-ty elenemt z j-tym elementem
    genotyp[i], genotyp[j] = genotyp[j], genotyp[i]


# O(len(genotypA)) -> O(ilosc_miast)
def krzyzuj(genotypA, genotypB):
    wielkosc = len(genotypA)

    # losujemy index startowy i koncowy
    start = random.randint(0, wielkosc)
    koniec = random.randint(0, wielkosc)

    # Jako wartosc ktora bedzie odpowiadala pustemu elemntowi oznaczamy -1
    pusty = -1

    # tworzymy nasz pusty genotyp ktory bedzie wynikiem krzyzowania
    r = [pusty] * wielkosc

    # wypelniamy nowy genotyp kawalkiem genotypuA
    r[start:koniec] = genotypA[start:koniec]

    # szukamy liczb ktore nie znalazy sie w nowyej tablicy
    i = 0
    for g in genotypB:
        # jesli liczba znajduje sie w tablicy, lecimy dalej
        if g in r:
            continue

        # jesli nie ma jej w tablicy szukamy pierwszego wolnego miejsca
        while r[i] is not pusty:
            i += 1

        # przypisujemy liczbe ktorej brakuje w skrzyzowanym genotypie
        r[i] = g

    return r


# O(len(miasta)) -> O(ilosc_miast)
def ocen(genotyp, miasta):
    # lista kluczy w miasta, ktora bedziemy uzywac pomocniczo do iteracij,
    # poniewaz w strukturach dict, ktora jest miasta, nie mozna iterowac
    # przez index, ktory jest liczba, wiec trzeba uzywac kluczy
    k = list(miasta.keys())

    # Indeksy miast miedzy ktorymi bedziemy skakac, do aktualnego,
    # przypisujemy juz pierwszy element genotypu
    indx_aktualne = genotyp[0]
    indx_nastepne = 0
    # Laczna odleglosc podrozy
    odleglosc = 0

    # Lista odwiedzonych miast, zeby miec pewnosc, ze gdzies nie zabladzimy
    odwiedzone = [False] * len(miasta)
    odwiedzone[indx_aktualne] = True

    # Przechodzimy przez nasze potenjalne rozwiazanie, pomijajac 1 element,
    # bo jest juz przypisany
    for i in range(1, len(miasta)):     # O(len(miasta) - 1)

        # Czytamy nastepny indeks
        indx_nastepne = genotyp[i]

        # Przypisujemy wspolrzedne dpowiadajace miasta z tego indeksu
        akt_miasto_wspol = miasta[k[indx_aktualne]]
        nas_miasto_wspol = miasta[k[indx_nastepne]]

        # Przekazujemy wspolrzedne do oblicz_dystans(), i wyliczona odleglosc
        # przypisujemy do wartosci tymczasowej odleglosc_miedzy
        odleglosc_miedzy = oblicz_dystans(akt_miasto_wspol["X"], akt_miasto_wspol["Y"], nas_miasto_wspol["X"], nas_miasto_wspol["Y"])

        # Jesli chodzimy w kolko albo stoimy w jedmy miejscu zwracamy
        # nieskonczonosc jako kara
        if odwiedzone[indx_nastepne] is True or odleglosc_miedzy == 0:
            return float('inf')

        # Oznaczamy ze bylismy juz w danym miescie
        odwiedzone[indx_nastepne] = True

        # Dodajemy nasza odleglosc do sumy wszystkich odl, zmieniamy aktualny
        # indeks bo przyjechalismy juz do innego miasta
        odleglosc += odleglosc_miedzy
        indx_aktualne = indx_nastepne

    # wracamy do pierwszego miasta
    akt_miasto_wspol = miasta[k[genotyp[len(genotyp) - 1]]]
    nas_miasto_wspol = miasta[k[genotyp[0]]]
    odleglosc += oblicz_dystans(akt_miasto_wspol["X"], akt_miasto_wspol["Y"], nas_miasto_wspol["X"], nas_miasto_wspol["Y"])

    return odleglosc


def znajdz_rozwiazanie_alg_genetycznym(
        wielkosc_populacji,
        ilosc_generacji,
        miasta):
    ilosc_miast = len(miasta)

    populacja = [stworz_genotyp(ilosc_miast) for _i in range(0, wielkosc_populacji)]   # O(wielkosc_populacji * ilosc_miast) 

    s = [populacja[0]] * wielkosc_populacji
    # Caly for, O(ilosc_generacji * wielkosc_populacji * (log(wielkosc_populacji) + ilosc_miast)
    for _i in range(0, ilosc_generacji):    # O(ilosc_generacji)
        # W naszym przypadku lepsze genotypy maja mniejszy wynik (mniejsza
        # przebyta odleglosc),wiec sortujemy od najmniejszego wyniku do
        # najwiekszego
        s = sorted(populacja, key=lambda i: ocen(i, miasta))  # O(wielkosc_populacji * log(wielkosc_populacji) + wielkosc_populacji * ilosc_miast) ->
        # O(wielkosc_populacji * (log(wielkosc_populacji) + ilosc_miast))

        # Przeprowadzamy te same operaje co w przypadku zad3
        nowa_populacja = []
        # caly for, O((wielkosc_populacji / 2) * ilosc_miast) -> O(wielkosc_populacji * ilosc_miast)
        for i in range(0, wielkosc_populacji, 2):   # O(wielkosc_populacji / 2)
            if i + 1 >= wielkosc_populacji:
                nowa_populacja.append(s[i])
                continue

            p1, p2 = s[i], s[i + 1]
            c1 = krzyzuj(p1, p2)    # O(ilosc_miast)
            c2 = krzyzuj(p2, p1)    # O(ilosc_miast)

            if random.random() < 0.05:
                mutuj(c1)       # O(1)
            if random.random() < 0.06:
                mutuj(c2)       # O(1)

            nowa_populacja.append(c2)
            nowa_populacja.append(c2)

        populacja = nowa_populacja

    s = sorted(populacja, key=lambda i: ocen(i, miasta)) # O(wielkosc_populacji * (log(wielkosc_populacji) + ilosc_miast))
    return s[0]


ilosc_populacji = int(input("Podaj ilosc populacji"))
ilosc_generacji = int(input("Podaj ilosc generacji"))

ilosc_miast = int(input("Podaj ilosc miast "))
mapa = {}
for i in range(0, ilosc_miast):  # O(ilosc_miast)
    akt_litera = chr(65 + i)

    print(F"Dla punktu: {akt_litera} -----")
    kX = float(input(F"{akt_litera}: X = "))
    kY = float(input(F"{akt_litera}: Y = "))

    mapa.update({akt_litera: {"X": kX, "Y": kY}})

# graf = {
#         'A': {'A': 0,  'B': 43, 'C': 62, 'D': 69, 'E': 85},
#         'B': {'A': 83, 'B': 0,  'C': 17, 'D': 93, 'E': 6},
#         'C': {'A': 85, 'B': 79, 'C': 0,  'D': 57, 'E': 64},
#         'D': {'A': 72, 'B': 78, 'C': 71, 'D': 0,  'E': 58},
#         'E': {'A': 49, 'B': 13, 'C': 92, 'D': 44, 'E': 0}, }


# O(ilosc_generacji * wielkosc_populacji * (log(wielkosc_populacji) + ilosc_miast))
r = znajdz_rozwiazanie_alg_genetycznym(ilosc_populacji, ilosc_generacji, mapa)

print("Rozwiazanie ------")
k = list(mapa.keys())
for i in range(0, len(r)):      # O(len(r))
    print(f"{i}: {k[r[i]]}")

odl = ocen(r, mapa)
print(f"Odleglosc aby przejsc przez wszystkie miasta to {odl}")
