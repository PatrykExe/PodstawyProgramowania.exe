lista = [-2, 0, 4, 12, -5]

lista_kwadratowa = list(map(lambda x: x**2, lista))

lista2 = [4, 10, 12, 9, 5]
#Zadanie 1.1

potegi = [(x ** 1, x ** 2, x ** 3, x ** 4) for x in lista2]
#Zadanie 1.2
potegi2 = list(map(lambda x: (x**1, x**2, x**3, x**4), lista2))
print(potegi2)


#Zadanie 1.3,
lista_dat = ['20241101', '20231223', '20220711', '20230503']
lista_dat_slowniki = list(map(lambda x: {'rok': int(x[:4]), 'miesiąc': int(x[4:6]), 'dzień': int(x[6:])}, lista_dat))
print(lista_dat_slowniki)