spørsmål = input("Venligst skriv inn alder: ") 
alder = int(spørsmål)
if alder < 12:
    print(f"Siden du er {alder} år gammel, må du betale 80 kroner.")

elif alder <= 17:
    print(f"Siden du er {alder} år gammel, må du betalle 100 kroner.")

else:
    print(f"Siden du er {alder} år gammel, må du betale 140 kroner.")   