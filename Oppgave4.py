karakterregister = {
    "Martin": 1,
    "Jens": 2,
    "Felix": 3,
    "Ole": 4,
    "Kasper": 5,
    "Fredrik": 6
}

fil_navn = "karakter.txt"

with open(fil_navn, "w") as fil:
    for elev, karakter in karakterregister.items():
        fil.write(f"{elev}, {karakter}\n")

with open(fil_navn, "r",) as fil:
    innhold = fil.read()
    print(innhold)
    
gjennomsnitt = sum(karakterregister.values()) / len(karakterregister)
print(f"Gjennomsnittskarakteren er {gjennomsnitt}")

    

 