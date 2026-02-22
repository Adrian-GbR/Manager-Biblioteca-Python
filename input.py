#1
def gaseste_produs(produse, nume_produs):
    try:
        valoarea = produse[nume_produs]
        return valoarea
    except KeyError:
        return "Produs negăsit"

stoc = {
    "paine": 5,
    "lapte": 7,
    "mere": 10,
    "ciocolata": 15
}

alegere_produs = input("Ce produs cautati?: ")
verificare = gaseste_produs(stoc, alegere_produs)
print(verificare)
# 2
