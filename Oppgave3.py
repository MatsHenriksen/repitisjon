def gjennomsnitt(liste):
    if len(liste) == 0:
        return 0
    else:
        return sum(liste) / len(liste)

print(gjennomsnitt([]))
print(gjennomsnitt([1,2,3]))
print(gjennomsnitt([10,20,30,40]))