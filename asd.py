import json

# functii
def salvare_sold(sold, istoric):
    date_de_salvat = {
        "sold": sold,
        "istoric": istoric
    }
    with open("date_cont.json", "w") as fisier:
        json.dump(date_de_salvat, fisier)

def incarca_sold():
    try:
        with open("date_cont.json", "r") as fisier:
            date = json.load(fisier)
            return date["sold"], date["istoric"]
    except FileNotFoundError:
        return 0, []

def prognoza(sold, depunere_lunara, tinta, dobanda):
    while True:
        introducere_depunere_lunara = input("Stabiliti o suma lunara: ")
        depunere_lunara = introducere_depunere_lunara
        if not depunere_lunara.isdigit():
            print("Introduceti un numar valid!")
            continue
        else:
            depunere_lunara = int(depunere_lunara)
            break
    while True:
        introducere_tinta = input("Stabiliti o suma finala: ")
        tinta = introducere_tinta
        if not tinta.isdigit():
            print("Introduceti un numar valid!")
            continue
        else:
            tinta = int(tinta)
            break
    luna = 0
    while sold < tinta:
        sold += depunere_lunara
        # Apoi se aplică dobânda la noul sold
        sold += sold * dobanda 
        luna += 1
    return f"Cu o dobanda de 10% pe an, in {luna} luni vei ajunge la suma stabilita({int(sold)} lei.)!"    

def depunere(sold, suma_de_depus):
    noul_sold = sold + suma_de_depus
    mesaj = f"A-ti depus suma de {suma_de_depus} lei."
    return noul_sold, mesaj

def retragere(sold, suma_de_retras):
    if sold >= suma_de_retras:
        noul_sold = sold - suma_de_retras
        mesaj = f"A-ti retras suma de {suma_de_retras} lei."
        succes_status = True
    else:
        noul_sold = sold
        mesaj = f"Fonduri insuficiente pentru retragerea de {suma_de_retras} lei."
        succes_status = False
    return noul_sold, mesaj, succes_status

def istoric_(istoric):
    if not istoric:
        print("Istoricul este gol!")
    else:
        for index, nr in enumerate(istoric, start=1):
            print(f"{index}. {nr}")

# variabile
sold, istoric = incarca_sold()
depunere_lunara = 0
tinta = 0
dobanda = 0.0083333333333333
# programul
while True:
    print("\n--- Meniu Gestiune Cont ---")
    print("1. Depunere bani")
    print("2. Retragere bani")
    print("3. Vezi istoric")
    print("4. Calculare randament")
    print("5. Afisare sold")
    print("6. Ieșire")
    
    introducere_meniu = input("Alege o opțiune (1-4): ")
    optiune = introducere_meniu
    
    if optiune == "1":
        while True:
            text_utilizator = input("Ce suma doriti sa depuneti?: ")
            try:
                suma = float(text_utilizator)
                if suma <= 0:
                    print("Suma minima pentru depunere este de 1 leu.")
                else:
                    sold, tranzactie = depunere(sold, suma)
                    istoric.append(tranzactie)
                    print(tranzactie)
                    salvare_sold(sold, istoric)
                    break
            except ValueError:
                print("Eroare: Te rog introdu un număr valid (ex: 100 sau 100.5)!")
            continue
    elif optiune == "2":
        while True:
            text_utilizator = input("Ce suma doriti sa retrageti?: ")
            try:
                suma = float(text_utilizator)
                sold, tranzactie, status = retragere(sold, suma)
                istoric.append(tranzactie)
                print(tranzactie)
                salvare_sold(sold, istoric)
                break
            except ValueError:
                print("Eroare: Te rog introdu un număr valid (ex: 100 sau 100.5)!")
                continue
    elif optiune == "3":
        istoric_(istoric)
    elif optiune == "4":
        rezultat = prognoza(sold, depunere_lunara, tinta, dobanda)
        print(rezultat)
    elif optiune == "5":
        print(f"Soldul dvs: {sold} lei.")
    elif optiune == "6":
        print("La revedere!")
        break  # Această comandă oprește bucla
    else:
        print("Comanda invalida!")