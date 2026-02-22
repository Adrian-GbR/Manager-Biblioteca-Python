fructe = ["mere", "banane", "mure", "portocale", "mandarine"]
lista_noua = [fruct for fruct in fructe if fruct[0] == "m"]
# 
preturi = [150, 80, 200, 50, 120]
preturi_noi = [pret - 20 if pret > 100 else pret for pret in preturi]
# 
orase_temp = {
    "București": 28,
    "Atena": 35,
    "Madrid": 32,
    "Oslo": 15,
    "Roma": 31
}
orase_calde = {cheie: valoare for cheie, valoare in orase_temp.items() if valoare > 30}
# 
coduri_murdare = [" pC", "Monitor ", "  tastatura", "Mouse"]
coduri_curate = [cuvant.strip().upper() for cuvant in coduri_murdare]
# 
preturi_raw = ["10", "-5", "0", "25", "99"]
preturi_raw_noi = [int(p) for p in preturi_raw if int(p) > 0]
# 
rafturi = [[10, 20], [30, 40], [50, 60]]
toate_preturile = [pret for raft in rafturi for pret in raft if pret > 30]
# 
mix_date = [10, "laptop", 5, "mouse", 20, "tastatura"]
numere_dublate = [nr*2 for nr in mix_date if type(nr) == int]
# 
scoruri = {"Andrei": 45, "Bogdan": 70, "Camelia": 30, "Daria": 90}
scoruri_nou = {cheie: ("PRO" if valoare >= 50 else "Incepator") for cheie, valoare in scoruri.items()}
# 
note_clasa = [[4, 9, 5], [10, 3], [7, 8, 4]]
note_finale = [nota for note in note_clasa for nota in note if nota >=5]
# 
