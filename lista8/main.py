import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


def wczytaj_dane():
    df = pd.read_csv("wydatki_2026.csv")
    df["data"] = pd.to_datetime(df["data"])
    df["miesiac"] = df["data"].dt.strftime("%Y-%m")
    return df


def menu():
    print("\n==== MOJ BUDZET ==========")
    print("1. Podstawowe statystyki")
    print("2. Wydatki wedlug kategorii")
    print("3. Wydatki w kolejnych miesiacach")
    print("4. Filtruj transakcje")
    print("5. Najwieksze wydatki")
    print("6. Wykresy")
    print("0. Zakoncz")


def statystyki(df):
    ile = len(df)
    suma = df["kwota"].sum()
    srednia = np.mean(df["kwota"])
    najmniej = df["kwota"].min()
    najwiecej = df["kwota"].max()

    print("\nPodstawowe statystyki:")
    print("Liczba transakcji:", ile)
    print(f"Suma wydatkow: {suma:.2f} zl")
    print(f"Sredni wydatek: {srednia:.2f} zl")
    print(f"Najmniejszy wydatek: {najmniej:.2f} zl")
    print(f"Najwiekszy wydatek: {najwiecej:.2f} zl")


def kategorie(df):
    kat = df.groupby("kategoria")["kwota"].sum().sort_values(ascending=False)
    calosc = kat.sum()

    print("\nWydatki wedlug kategorii:")
    for nazwa, kwota in kat.items():
        procent = (kwota / calosc) * 100
        print(f"- {nazwa}: {kwota:.2f} zl ({procent:.1f}%)")

    print(f"\nNajwiecej poszlo na: {kat.index[0]} ({kat.iloc[0]:.2f} zl)")


def miesiace(df):
    mies = df.groupby("miesiac")["kwota"].sum().sort_index()

    print("\nWydatki w kolejnych miesiacach:")
    for m, kwota in mies.items():
        print(f"{m} -> {kwota:.2f} zl")

    print(f"\nNajdrozszy miesiac: {mies.idxmax()} ({mies.max():.2f} zl)")


def filtruj(df):
    kat = input("Podaj kategorie: ").strip()
    min_kwota = float(input("Podaj minimalna kwote: "))

    wynik = df[(df["kategoria"].str.lower() == kat.lower()) & (df["kwota"] >= min_kwota)]

    if len(wynik) == 0:
        print("Brak pasujacych transakcji.")
    else:
        wynik_pokaz = wynik[["data", "opis", "kwota", "kategoria"]].copy()
        wynik_pokaz["data"] = wynik_pokaz["data"].dt.strftime("%Y-%m-%d")
        print()
        print(wynik_pokaz.to_string(index=False))


def top5(df):
    najwieksze = df.sort_values("kwota", ascending=False).head(5).copy()
    najwieksze["data"] = najwieksze["data"].dt.strftime("%Y-%m-%d")

    print("\n5 najwiekszych wydatkow:")
    print(najwieksze[["data", "opis", "kwota"]].to_string(index=False))


def wykresy(df):
    kat = df.groupby("kategoria")["kwota"].sum().sort_values(ascending=False)
    mies = df.groupby("miesiac")["kwota"].sum().sort_index()

    plt.figure(figsize=(9, 5))
    plt.bar(kat.index, kat.values)
    plt.title("Suma wydatkow wedlug kategorii")
    plt.xlabel("Kategoria")
    plt.ylabel("Kwota [zl]")
    plt.xticks(rotation=30)
    plt.tight_layout()
    plt.show()

    plt.figure(figsize=(9, 5))
    plt.plot(mies.index, mies.values, marker="o")
    plt.title("Wydatki w kolejnych miesiacach")
    plt.xlabel("Miesiac")
    plt.ylabel("Kwota [zl]")
    plt.grid(True)
    plt.tight_layout()
    plt.show()


def main():
    df = wczytaj_dane()
    print(f"Wczytano {len(df)} transakcji.")

    while True:
        menu()
        opcja = input("Wybierz opcje: ").strip()

        if opcja == "1":
            statystyki(df)
        elif opcja == "2":
            kategorie(df)
        elif opcja == "3":
            miesiace(df)
        elif opcja == "4":
            filtruj(df)
        elif opcja == "5":
            top5(df)
        elif opcja == "6":
            wykresy(df)
        elif opcja == "0":
            print("Do widzenia!")
            break
        else:
            print("Nie ma takiej opcji, sprobuj jeszcze raz.")


if __name__ == "__main__":
    main()