# 📝 Exercicis sobre tuples

# 1️⃣ Crea una tupla amb els noms de 5 ciutats i mostra la segona i la penúltima ciutat.
ciutats = ("Corea", "Noruega", "Filipinas", "Rumania", "Alemanya")
print(ciutats[-2], ciutats[1])

# 2️⃣ Donada una tupla amb números enters, compta quantes vegades apareix el número 3 a la tupla.
num = (1,2,3,4,3,6,3,8,9)
print(num.count(3))

# 3️⃣ Crea una funció que rebi una tupla amb números i retorni una tupla nova amb els números ordenats de menor a major.
def ordenar(num):
    nova = sorted(num)
    return nova

hola = (4,6,8,2,1,9,70,-3)
adeu = ordenar(hola)
print(adeu)

