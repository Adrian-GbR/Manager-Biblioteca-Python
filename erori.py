# 1
def numar_sigur(text):
    try:
        nr = int(text)
        return nr
    except ValueError:
        return "Eroare: Nu este un număr valid"
#2
def gaseste_produs(produse, nume_produs):
    try:
        valoarea = produse[nume_produs]
        return valoarea
    except KeyError:
        return "Produs negăsit"
# 3

