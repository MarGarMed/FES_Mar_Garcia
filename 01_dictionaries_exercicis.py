###
# EXERCICIS (diccionaris)
###

# Exercici 1: Crear un diccionari
# Crea un diccionari anomenat estudiant amb les claus "nom", "edat" i "assignatures"
# (aquesta última, una llista amb tres assignatures). Imprimeix-lo.
Marc = {
    "Nom": "Marc",
    "Edat": 20,
    "Personalitat": "tonto",
    "Notes": [4.45, 6,7],
    "Novies": {
        "Física": "Regina",
        "Osona": "Marta",
        "Alicante": "Manuela"
    }
}


# Exercici 2: Accedir i modificar
# Imprimeix la segona assignatura de l'estudiant i canvia'n l'edat a un valor nou.
# print(f"En {Marc["Nom"]} té {Marc['Edat']} anys, és molt {Marc['Personalitat']} i té 3 novies: {Marc["Novies"]["Física"]}, {Marc["Novies"]["Osona"]} i {Marc["Novies"]["Alicante"]}")
# Marc["Edat"] = 67
# Marc["Notes"][0] = 12
# print(Marc["Edat"], Marc["Notes"])


# Exercici 3: Afegir i eliminar
# Afegeix la clau "grau" a l'estudiant i elimina després la clau "edat" amb del.
Marc["Millor_amiga"] = "Mar"
del Marc["Edat"]
print(Marc)

# Exercici 4: Comprovar claus
# Comprova amb in si existeixen les claus "nom" i "email" i imprimeix el resultat.
print(f"És la Mar la millor amiga d'en Marc? {"Millor_amiga" in Marc}")

# Exercici 5: Recórrer un diccionari
# Recorre el diccionari amb un bucle for i items() i imprimeix cada parella com "clau: valor".
for clau, valor in Marc.items():
    print(f"{clau}: {valor}")

# Exercici 6: Comptar paraules
# Donada la llista de paraules:
paraules = ["sol", "lluna", "sol", "estrella", "lluna", "sol"]
# Crea un diccionari que indiqui quantes vegades apareix cada paraula.
dic = { }
dic["sol"] = paraules.count("sol")
dic["lluna"] = paraules.count("lluna")
dic["estrella"] = paraules.count("estrella")
print(dic)

