from czlowiek import Czlowiek
class CzlowiekRozumny:
    l_ludzi = 0
    def __init__(self, plec, imie, nazwisko, wiek):
        self.imie = imie
        self.nazwisko = nazwisko
        self.wiek = wiek
        self.plec = plec
        CzlowiekRozumny.l_ludzi += 1
    def PostarzSie(self, OIle):
        self.wiek += OIle
    def ZmienImie(self, NoweImie):
        imie = NoweImie
    def PokazInfo(self):
        print(self.imie, self.nazwisko, self.wiek, self.plec)

czlowiek1 = CzlowiekRozumny("Mężczyzna", "Włodzimież", 'Grzegrzółka', 57)
print(czlowiek1.imie, czlowiek1.nazwisko, czlowiek1.wiek)
czlowiek1.PokazInfo()
czlowiek1.PostarzSie(10)
czlowiek1.PokazInfo()




#------------------------------------------------
class wektor:
    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z
    #def __str__(self):
    #    return f'[{self.x}, {self.y}, {self.z}]'
    def __str__(self):
        return str(list(vars(self).values()))
    def __add__(self, other):
        return wektor(self.x + other.x, self.y + other.y, self.z + other.z)
    def __eq__(self, other):
        if self.x == other.x and self.y == other.y and self.z == other.z:
            return True
        else:
            return False
w1 = wektor(2, 4, 7)
w2 = wektor(-3, 9, 1)
w3 = w1 + w2
print(w3)

#-------------------------------------------------gi
class Nauczyciel(Czlowiek):
    def __init__(self, imie, nazwisko, wiek, stopien_awansu, staz_pracy, egzaminator_cke, przedmioty):
        super().__init__(imie, nazwisko, wiek)
        self.stopien_awansu = stopien_awansu
        self.staz_pracy = staz_pracy
        self.egzaminator_cke = egzaminator_cke
        self.przedmioty = przedmioty
    def przedmioty(self):
        super().przedstaw_sie()
        print(f'awans: {self.stopien_awansu}, staz: {self.staz_pracy}, cke: {self.egzaminator_cke}, przedmioty: {self.przedmioty()}')
    def __eq__(self, other):
        if vars(self) == vars(other):
            return True
        else:
            return False
n1 = Nauczyciel('Włodzimierz', "Sikorski", 41, 'mianowany', 10, False, ['J. Niemiecki', 'J. Francuski', 'J. Łaciński'])
n1.przedstaw_sie()
n1.starzej_sie(11)
n1.przedstaw_sie()

n2 = Nauczyciel('Aleksander', "Dostojewski", 41, 'niemianowany', 3, False, ['J. Niemiecki', 'J. Francuski', 'J. Łaciński'])
n3 = Nauczyciel('Aleksander', "Dostojewski", 41, 'niemianowany', 3, False, ['J. Niemiecki', 'J. Francuski', 'J. Łaciński'])

# Identyczme
print(n2 is n3)

# Czy są równe
print(n2 == n3)