biblioteca = [{"titlu": "Cartea 1", "autor": "Autor 1", "disponibil": True}, {"titlu": "Cartea 2", "autor": "Autor 2", "disponibil": False}, {"titlu": "Cartea 3", "autor": "Autor 3", "disponibil": True}]

def afiseaza_carti(biblioteca):
    total = 0
    for carte in biblioteca:
        if carte["disponibil"] == True:
            total += 1
    print(f"Biblioteca are {total} carti disponibile din {len(biblioteca)} totale.")
    for carte in biblioteca:
        print(f"Titlu: {carte['titlu']}, Autor: {carte['autor']}, Disponibil: {'Da' if carte['disponibil'] else 'Nu'}")

def imprumuta_carte(biblioteca, titlu_carte):
    for carte in biblioteca:
        if carte["titlu"].lower() == titlu_carte.lower():
            if carte["disponibil"]:
                carte["disponibil"] = False
                return f"Ați împrumutat {carte['titlu']}."
            else:
                return f"Ne pare rău, {carte['titlu']} este deja împrumutată."
    return "Cartea nu a fost găsită în bibliotecă."

def returneaza_carte(lista, titlu_cautat):
    for carte in lista:
        if carte["titlu"].lower() == titlu_cautat.lower():
            if not carte["disponibil"]:
                carte["disponibil"] = True
                return f"Ați returnat {carte['titlu']}."
            else:                
                return f"{carte['titlu']} nu a fost împrumutată."
    return "Cartea nu a fost găsită în bibliotecă."

def adauga_carte(biblioteca, titlu, autor):
    for carte in biblioteca:
        if carte["titlu"].lower() == titlu.lower():
            return f"Cartea {carte['titlu']} este deja in biblioteca!"
        
        noua_carte = {
            "titlu": titlu,
            "autor": autor,
            "disponibil": True
        }
        biblioteca.append(noua_carte)
        return f"Succes: Cartea '{titlu}' a fost adăugată!"

while True:
    print("\nMeniu:")
    print("1. Afișează cărțile disponibile")
    print("2. Împrumută o carte")
    print("3. Returnează o carte")
    print("4. Adauga o carte")
    print("5. Ieși")
    alegere = input("Alegeți o opțiune: ")
    if alegere == "1":
        afiseaza_carti(biblioteca)
    elif alegere == "2":
        titlu_carte = input("Introduceți titlul cărții pe care doriți să o împrumutați: ")
        rezultat = imprumuta_carte(biblioteca, titlu_carte)
        print(rezultat)
    elif alegere == "3":
        titlu_carte = input("Introduceți titlul cărții pe care doriți să o returnați: ")
        rezultat = returneaza_carte(biblioteca, titlu_carte)
        print(rezultat)
    elif alegere == "4":
        titlu = input("Introduceti titlul cartii: ").capitalize()
        autor = input("Introduceti autorul cartii: ").capitalize()
        rezultat = adauga_carte(biblioteca, titlu, autor)
        print(rezultat) 
    elif alegere == "5":
        print("La revedere!")
        break

