class motorsykkel:
    def __init__(self, merke, hastighet, antallKm):
        self.merke = merke
        self.hastighet = hastighet
        self.antallKm = antallKm


    def øk_km(self, ny_Distance):
        self.antallKm += ny_Distance

    def klasse_tekst(self):
        return f"{self.merke} har kjørt i {self.antallKm}. "

 
min_motersykkel = motorsykkel("Honda", 220, 200)
min_motersykkel.øk_km(200)

print(min_motersykkel.klasse_tekst())