import random
# Zad 1.1
liczba = 127
print(type(liczba))
print(dir(liczba))

# Zad 1.2
napis = 'informatyka'
print(type(liczba))
print(dir(liczba))

# Zad 1.3
def suma_cyfr(liczba):
    liczba2 = str(liczba)
    suma = 0
    for i in liczba2:
        i = int(i)
        suma += i
    return suma

# 2.1
lista = [3, 7, 8, 1, 9] # mozna
krotka = (3, 7, 8, 1, 9) # co to to nie
napis2 = 'matematyka' # nie ale tak