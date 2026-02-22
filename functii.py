# 1
def curata_codul(lista):
    rezultat = [cuvant.strip().upper() for cuvant in lista]
    return rezultat
# 2
def evaluare_note(nota):
    rezultat = "Admis" if nota >=5 else "Respins"
    return rezultat
# 3
def filtrare_cuvinte(lista, lungime_min):
    rezultat = [cuvant for cuvant in lista if len(cuvant) > lungime_min]
    return rezultat
# 4
def calculeaza_profit(venit, cheltuieli, impozit=0.1):
    profit = (venit - cheltuieli) * (1 - impozit)
    return profit
# 5
def proceseaza_stoc(lista):
    suma = sum([int(nr) for nr in lista])
    return suma
# 6
def analiza_text(text):
    lungime = len(text)
    verificare = lungime > 50
    rezultat = {
        "nr_caractere": lungime,
        "este_lung":    verificare
    }
    return rezultat
# 7
def transforma_celsius(farenheit):
    celsius = (farenheit - 32) * 5/9
    return celsius
def stare_apa(farenheit):
    grade_c = transforma_celsius(farenheit)
    avertizare = "Gheata" if grade_c <= 0 else "Lichid"
    return avertizare
# 8
def suma_pare(lista):
    suma = sum([nr for nr in lista if nr % 2 == 0])
    return suma
