# def gaseste_produs(produse, nume_produs):
#     try:
#         valoarea = produse[nume_produs]
#         return valoarea
#     except KeyError:
#         return "Produs negăsit"

# stoc = {
#     "paine": 5,
#     "lapte": 7,
#     "mere": 10,
#     "ciocolata": 15
# }
# total_plata = 0
# while True:
#     alegere_produs = input("Ce produs cautati?(stop pentru a total): ").lower()
#     if alegere_produs == "stop":
#         print(f"Total de plata: {total_plata} lei")
#         print("La revedere!")
#         break
#     verificare = gaseste_produs(stoc, alegere_produs)
#     if isinstance(verificare, int):
#         print(f"Produsul {alegere_produs.capitalize()} costa {verificare} lei.")
#         total_plata += verificare
#     else:   print(verificare)
# # 
studenti = [
    {"nume": "Ana", "nota": 9},
    {"nume": "Dan", "nota": 4},
    {"nume": "Ema", "nota": 10},
    {"nume": "Ion", "nota": 3},
    {"nume": "Mara", "nota": 7}
]
# def gaseste_admisi(cautat):
#     for student in studenti:
#         if student["nume"].lower() == cautat.lower():
#             return f"Studentul {student['nume']} are nota {student['nota']}."
#     return "Student negăsit."
# while True:
#     cautat = input("Introduceți numele studentului (sau 'stop' pentru a ieși): ")
#     if cautat.lower() == "stop":
#         print("La revedere!")
#         break
#     rezultat = gaseste_admisi(cautat)
#     print(rezultat)
# 
# def actualizeaza_nota(lista, nume_cautat, nota_noua):
#     for student in lista:
#         if student["nume"].lower() == nume_cautat.lower():
#             student["nota"] = nota_noua
#             return True
#     return False
# 
