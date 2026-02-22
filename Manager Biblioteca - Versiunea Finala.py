import json
import time
import os

def curata_ecranul():
    # 'nt' înseamnă Windows, altfel e Linux/Mac
    os.system('cls' if os.name == 'nt' else 'clear')

def incarcare_date():
    try:
        with open("biblioteca.json", "r") as fisier:
            return json.load(fisier)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}

def salvare_date(biblioteca):
    with open("biblioteca.json", "w") as fisier:
        json.dump(biblioteca, fisier, indent=4) # indent=4 face fisierul JSON usor de citit

def stergere_carte(biblioteca, titlu): 
    curata_ecranul()
    print("--- Stergere din Biblioteca ---\n")
    for lista in biblioteca.values():
        for carte in lista:
            if carte["titlu"].lower() == titlu.lower():
                if not carte["citita"]:
                    print(f"Atenție: Cartea '{carte['titlu']}' nu a fost citită.")
                    confirmare = input("Confirmare stergere (da/nu): ").lower()
                    if confirmare != "da":
                        return "Ștergere anulată."
                
                lista.remove(carte)
                salvare_date(biblioteca)
                return f"Cartea '{carte['titlu']}' a fost ștearsă cu succes!"
    return "Cartea nu a fost găsită."

def schimbare_status(biblioteca, titlu):
    curata_ecranul()
    print("--- Status in Biblioteca ---\n")
    for lista in biblioteca.values():
        for carte in lista:
            if carte["titlu"].lower() == titlu.lower():
                if carte["citita"]:
                    return f"Ai citit deja cartea '{carte['titlu']}'."
                else:   
                    carte["citita"] = True
                    salvare_date(biblioteca)
                    return f"Felicitari! Ai terminat de citit cartea: {carte['titlu']}."
    return f"Cartea cu titlul: {titlu.capitalize()} nu a fost gasita!"

def statistici(biblioteca):
    curata_ecranul()
    print("--- Statistici Biblioteca ---\n")
    if not biblioteca:
        return "Biblioteca este goala."
    
    citite = 0
    totale = 0
    lista_afisare = []
    
    for categorie, lista in biblioteca.items():
        for carte in lista:
            status = "Da" if carte["citita"] else "Nu"
            lista_afisare.append(f"Titlu: {carte['titlu']} | Categorie: {categorie} | Citita: {status}")
            if carte["citita"]:
                citite += 1
            totale += 1

    for index, linie in enumerate(lista_afisare, start=1):
        print(f"{index}. {linie}")

    return f"\nREZUMAT:\nTotal carti: {totale}\nCarti citite: {citite}\nCarti necitite: {totale-citite}"

def afisare_biblioteca(biblioteca):
    curata_ecranul()
    print("--- Afisare Biblioteca ---\n")
    if not biblioteca:
        print("Biblioteca este goala.")
    else:
        for nume_categorie, lista_carti in biblioteca.items():
            print(f"\nCategoria: {nume_categorie}")
            for carte in lista_carti:
                status = "Da" if carte["citita"] else "Nu"
                print(f" - Titlu: {carte['titlu']} | Autor: {carte['autor']} | An: {carte['an']} | Citita: {status}")

def adaugare_carte(biblioteca, carte_noua, categorie):
    curata_ecranul()
    print("--- Adaugare in Biblioteca ---\n")
    if categorie not in biblioteca:
        biblioteca[categorie] = []
    
    # Verificam daca titlul exista deja in categoria respectiva
    if any(c['titlu'].lower() == carte_noua['titlu'].lower() for c in biblioteca[categorie]):
        return biblioteca, "Aceasta carte este deja in aceasta categorie."
    
    biblioteca[categorie].append(carte_noua)
    salvare_date(biblioteca)
    return biblioteca, "Carte adaugata cu succes!"

def cautare_carte(biblioteca, autor):
    curata_ecranul()
    print("--- Cautare in Biblioteca ---\n")
    print(f"Se cauta carti dupa autorul: {autor.capitalize()}...")
    time.sleep(1)
    
    gasit = []
    for categorie, lista in biblioteca.items():
        for carte in lista:
            if carte["autor"].lower() == autor.lower():
                gasit.append(f"'{carte['titlu']}' din categoria [{categorie}]")
    
    if not gasit:
        print("Nu au fost gasite carti dupa acest autor.")
    else: 
        print(f"S-au gasit {len(gasit)} carti:")
        for index, info in enumerate(gasit, start=1):
            print(f"{index}. {info}")

def meniu():
    print("--- Meniu Biblioteca ---\n")
    print("1. Afisare biblioteca")
    print("2. Adaugare carte")
    print("3. Cautare carte")
    print("4. Statistici")
    print("5. Schimbare status (Citita)")
    print("6. Stergere carte")
    print("0. Iesire")

# --- Logica Principala ---
biblioteca = incarcare_date()

while True:
    curata_ecranul()
    meniu()
    optiune = input("\nAlege o optiune: ")

    if optiune == "1":
        afisare_biblioteca(biblioteca)
        input("\nApasa Enter pentru a reveni la meniu...")
    
    elif optiune == "2":
        curata_ecranul()
        print("--- Adaugare in Biblioteca ---\n")
        cat = input("Categorie: ").capitalize()
        tit = input("Titlul: ").strip()
        aut = input("Autor: ").strip()
        while True:
            an_in = input("An publicatie: ")
            if an_in.isdigit():
                an_in = int(an_in)
                break
            print("Te rog introdu un numar valid pentru an!")
        
        noua_carte = {
            "titlu": tit.capitalize(),
            "autor": aut.capitalize(),
            "an": an_in,
            "citita": False
        }
        biblioteca, msg = adaugare_carte(biblioteca, noua_carte, cat)
        print(f"\n{msg}")
        input("\nApasa Enter pentru a reveni la meniu...")

    elif optiune == "3":
        if not biblioteca:
            print("\nBiblioteca este goala.")
        else:
            autor_cautat = input("\nIntrodu numele autorului: ")
            cautare_carte(biblioteca, autor_cautat)
        input("\nApasa Enter pentru a reveni la meniu...")

    elif optiune == "4":
        msg = statistici(biblioteca)
        print(msg)
        input("\nApasa Enter pentru a reveni la meniu...")

    elif optiune == "5":
        if not biblioteca:
            print("\nBiblioteca este goala.")
        else:
            t = input("\nIntrodu titlul cartii citite: ")
            print(schimbare_status(biblioteca, t))
        input("\nApasa Enter pentru a reveni la meniu...")

    elif optiune == "6":
        if not biblioteca:
            print("\nBiblioteca este goala.")
        else:
            t = input("\nIntrodu titlul cartii de sters: ")
            print(stergere_carte(biblioteca, t))
        input("\nApasa Enter pentru a reveni la meniu...")

    elif optiune == "0":
        print("\nSalvare date si inchidere program... La revedere!")
        salvare_date(biblioteca)
        break
    
    else:
        print("\nOptiune invalida!")
        time.sleep(1)