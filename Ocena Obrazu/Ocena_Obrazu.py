# Wymagane biblioteki:
# pip install opencv-python matplotlib numpy

import urllib.request
import cv2
import matplotlib.pyplot as plt
import numpy as np


def pobierz_obraz(url):
    naglowki = {
        "User-Agent": "Mozilla/5.0"
    }

    print("\nPobieranie:")
    print(url)

    request = urllib.request.Request(url, headers=naglowki)

    with urllib.request.urlopen(request) as odpowiedz:
        dane = odpowiedz.read()

    with open("obraz.jpg", "wb") as plik:
        plik.write(dane)

    obraz = cv2.imread("obraz.jpg")

    return obraz


def wyswietl_obraz(obraz, tytul):
    plt.figure(figsize=(8, 6))
    plt.imshow(cv2.cvtColor(obraz, cv2.COLOR_BGR2RGB))
    plt.title(tytul)
    plt.axis("off")
    plt.show()


def pogorsz_obraz(obraz):

    pogorszony = cv2.convertScaleAbs(
        obraz,
        alpha=0.3,
        beta=80
    )

    return pogorszony


def odtworz_obraz(pogorszony):
    # Odwrocenie: y = alpha * x + beta  =>  x = (y - beta) / alpha
    alpha = 0.3
    beta = 80

    odtworzony = cv2.convertScaleAbs(
        pogorszony,
        alpha=1.0 / alpha,
        beta=-beta / alpha
    )

    return odtworzony


def wyswietl_histogram_caly(obraz):
    szary = cv2.cvtColor(obraz, cv2.COLOR_BGR2GRAY)

    plt.figure(figsize=(8, 5))
    plt.title("Histogram calego obrazu")
    plt.xlabel("Jasnosc")
    plt.ylabel("Liczba pikseli")

    plt.hist(szary.ravel(), 256, [0, 256])

    plt.show()


def wyswietl_histogram_rgb(obraz):
    kolory = ("b", "g", "r")
    nazwy = ("Niebieski", "Zielony", "Czerwony")

    plt.figure(figsize=(8, 5))
    plt.title("Histogramy kanalow RGB")
    plt.xlabel("Wartosc piksela")
    plt.ylabel("Liczba pikseli")

    for i, kolor in enumerate(kolory):
        histogram = cv2.calcHist([obraz], [i], None, [256], [0, 256])
        plt.plot(histogram, color=kolor, label=nazwy[i])

    plt.legend()
    plt.show()


def ocen_jakosc(obraz):
    szary = cv2.cvtColor(obraz, cv2.COLOR_BGR2GRAY)

    srednia = np.mean(szary)
    odchylenie = np.std(szary)

    print("\n===== ANALIZA JAKOSCI ZDJECIA =====")
    print(f"Srednia jasnosc: {srednia:.2f}")
    print(f"Odchylenie standardowe: {odchylenie:.2f}")

    if srednia < 70:
        ocena = "Zdjecie jest prawdopodobnie niedoswietlone."
    elif srednia > 185:
        ocena = "Zdjecie jest prawdopodobnie przeswietlone."
    elif odchylenie < 40:
        ocena = "Zdjecie ma niski kontrast."
    else:
        ocena = "Zdjecie ma prawidlowa jakosc."

    print("\nWniosek:")
    print(ocena)

    return ocena


def popraw_jakosc(obraz):

    ycrcb = cv2.cvtColor(obraz, cv2.COLOR_BGR2YCrCb)

    ycrcb[:, :, 0] = cv2.equalizeHist(ycrcb[:, :, 0])

    poprawiony = cv2.cvtColor(
        ycrcb,
        cv2.COLOR_YCrCb2BGR
    )

    return poprawiony


def pobierz_poprawny_obraz():

    print("Program analizuje histogram obrazu.")
    print("Podaj bezposredni adres obrazu rozpoczynajacy sie od:")
    print("https://upload.wikimedia.org")
    print()

    print("Przykladowe sprawdzone adresy:")
    print("https://upload.wikimedia.org/wikipedia/commons/6/63/Klematis.jpg")
    print("https://upload.wikimedia.org/wikipedia/commons/2/24/Konica_C35.jpg")
    print("https://upload.wikimedia.org/wikipedia/commons/5/5e/Lagonda_M45_Tourer%2C_Bj._1933_%282009-08-07%29_ret2_Sp.jpg")
    print()

    print("Aby zakonczyc program wpisz: koniec")

    while True:

        url = input("\nPodaj URL obrazu: ")

        if url.lower() == "koniec":
            return None

        if not url.startswith("https://upload.wikimedia.org"):
            print("Blad: adres musi zaczynac sie od https://upload.wikimedia.org")
            continue

        try:

            obraz = pobierz_obraz(url)

            if obraz is None:
                print("Nie udalo sie wczytac obrazu.")
                continue

            return obraz

        except Exception as e:

            if "429" in str(e):
                print("\nBlad 429: Wikimedia Commons odrzucilo zapytanie.")
                print("Sprobuj wybrac inny obraz lub ponownie skopiowac adres URL.\n")
            else:
                print("\nWystapil blad:")
                print(e)


def main():

    obraz = pobierz_poprawny_obraz()

    if obraz is None:
        print("Program zakonczony.")
        return

    print("\nWyswietlanie obrazu oryginalnego.")
    print("Zamknij okno obrazu przyciskiem X aby kontynuowac.")

    wyswietl_obraz(obraz, "Obraz oryginalny")

    input("\nNacisnij ENTER aby utworzyc sztucznie pogorszona wersje obrazu...")

    pogorszony = pogorsz_obraz(obraz)

    print("\nWyswietlanie sztucznie pogorszonego obrazu.")
    print("Zamknij okno obrazu aby kontynuowac.")

    wyswietl_obraz(pogorszony, "Sztucznie pogorszony obraz")

    input("\nNacisnij ENTER aby wyswietlic histogram calego obrazu...")

    wyswietl_histogram_caly(pogorszony)

    input("\nNacisnij ENTER aby wyswietlic histogramy RGB...")

    wyswietl_histogram_rgb(pogorszony)

    input("\nNacisnij ENTER aby przeprowadzic analize jakosci obrazu...")

    ocen_jakosc(pogorszony)

    input("\nNacisnij ENTER aby poprawic jakosc przez wyrownanie histogramu...")

    poprawiony = popraw_jakosc(pogorszony)

    print("\nWyswietlanie obrazu po wyrownaniu histogramu.")
    print("Zamknij okno obrazu aby przejsc do kolejnego kroku.")

    wyswietl_obraz(poprawiony, "Poprawa: wyrownanie histogramu")

    input("\nNacisnij ENTER aby odtworzyc obraz przez odwrocenie pogorszenia...")

    odtworzony = odtworz_obraz(pogorszony)

    print("\nWyswietlanie obrazu po odwroceniu pogorszenia.")
    print("Zamknij okno obrazu aby zakonczyc program.")

    wyswietl_obraz(odtworzony, "Poprawa: odwrocenie pogorszenia")

    print("\nProgram zakonczony.")


main()