import json

try:
    with open("setari.json", "r") as fisier:
        setari = json.dump(fisier)
except FileNotFoundError:
    print("Fișierul nu a fost găsit. Folosim setările implicite.")
    setari = {"tema": "light", "limba": "romana"}