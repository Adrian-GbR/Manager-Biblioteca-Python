
# Pasul 1: Te duci la dulapul corect:
# raft = proiecte["Python App"] (Acum ai în mână lista cu toate task-urile de acolo).

# Pasul 2: Iei primul dosar (index 0):
# dosar = raft[0] (Acum ai în mână doar dicționarul primului task).

# Pasul 3: Citești ce scrie la prioritate:
# rezultat = dosar["prioritate"]

# În Python, poți face toate astea într-o singură linie, punând parantezele una după alta: proiecte["NumeProiect"][index][cheie_task].


carti = [
    {"titlu": "Enigma Otiliei", "autor": "G. Calinescu", "pagini": 450},
    {"titlu": "Maitreyi", "autor": "Mircea Eliade", "pagini": 200},
    {"titlu": "Ion", "autor": "Liviu Rebreanu", "pagini": 520}
]

produse = [
    {"nume": "Laptop", "pret": 3500},
    {"nume": "Mouse", "pret": 150},
    {"nume": "Monitor", "pret": 1200},
    {"nume": "Tastatura", "pret": 250}
]

proiecte = {
    "Web Design": [
        {"nume": "Alegere culori", "status": "Finalizat", "prioritate": "Mare"},
        {"nume": "Design Logo", "status": "In lucru", "prioritate": "Medie"}
    ],
    "Python App": [
        {"nume": "Salvare JSON", "status": "Nou", "prioritate": "Mare"},
        {"nume": "Interfata", "status": "Nou", "prioritate": "Mica"},
        {"nume": "Testare", "status": "Finalizat", "prioritate": "Medie"}
    ]
}

nr = 0

for carte in carti:
    if carte["titlu"] == "Maitreyi":
        print(carte["pagini"])
    if carte["titlu"] == "Enigma Otiliei":
        carte["pagini"] = 500

for produs in produse:
    if produs["pret"] > 1000:
        print(produs["nume"])

print(proiecte["Web Design"][1]["nume"])
proiecte["Web Design"].append({"nume": "Feedback client", "status": "Nou", "prioritate": "Mare"})

nr = sum(1 for task in proiecte["Python App"] if task["prioritate"] == "Mare")

# for proiect in proiecte["Python App"]:
#     if proiect["status"] == "Nou":
#         nr +=1
# nr = sum(1 for task in proiecte["Python App"] if task["status"] == "Nou")
print(nr)
        