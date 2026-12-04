###
# EXERCICIS (funcions)
###

# Exercici 1: Funció de salutació
# Crea una funció saludar_a(nom, salutacio="Hola") que imprimeixi la salutació seguida del nom.
# Prova-la amb i sense el segon argument.
def saludar_a(nom, salutacio="Howdy"):
    print(f"{salutacio} {nom}")

saludar_a("Mar")

# Exercici 2: Parell o senar
# Crea una funció es_parell(numero) que retorni True si el número és parell i False si no ho és.
def es_parell(numero):
    return numero%2==0
numero= int(input("Insereix un num: "))
print(es_parell(numero))

# Exercici 3: Mitjana d'una llista
# Crea una funció mitjana(numeros) que rebi una llista de números i en retorni la mitjana.
# Fes servir un bucle for.
def mitjana(numeros):
    suma = 0
    for i in numeros:
        suma += i
    return suma/len(numeros)
average = mitjana([2,2,2,2,2])
print(average)

# Exercici 4: Suma amb *args
# Crea una funció sumar_tot(*args) que retorni la suma de tots els números rebuts.
# Prova-la amb 2, 5 i 10 arguments.
def sumar_tot(*args):
    sum = 0
    for i in args:
        sum+=i
    return sum
suma = sumar_tot(7,7,-4)
print(suma)

# Exercici 5: Taula de multiplicar
# Crea una funció taula_multiplicar(numero, limit=10) que imprimeixi la taula de multiplicar
# del número fins al límit indicat, fent servir range().
def taula_multiplicar(numero, limit=10):
    for i in range(1, limit+1):
        print(f"{numero} * {i} = {numero*i}\n")

taula_multiplicar(4,8)

# Exercici 6: Informació amb **kwargs
# Crea una funció mostrar_perfil(**kwargs) que imprimeixi cada parella clau: valor.
# Crida-la amb les dades d'un estudiant (nom, edat, grau).
def mostra_perfil(**kwargs):
    for clau, valor in kwargs.items():
        print(f"{clau}: {valor}")

mostra_perfil(Nom="Mar", Edat=19, Ciutat="Granada")


# Exercici 7: Reconvertir exercicis anteriors
# Torna a l'exercici del factorial (while) i del màxim d'una llista (for)
# i converteix-los en funcions que retornin el resultat.


# Exercici 8: Comptar vocals
# Crea una funció comptar_vocals(text) que rebi una cadena de text i retorni quantes vocals
# (a, e, i, o, u) conté. Ha de funcionar tant amb majúscules com amb minúscules.
def comptar_vocals(text):
    vocals = "aeiouáàéèíìóòú"
    conut = 0;
    for i in text:
        if i in vocals:
            conut +=1
    return conut
print(comptar_vocals("Soy un tallarín que se mueve por aquí que se mueve por allá"))

# Exercici 9: Retorn múltiple (mínim i màxim)
# Crea una funció minim_i_maxim(numeros) que rebi una llista de números i retorni tant el valor
# mínim com el valor màxim alhora. Desempaqueta el resultat en dues variables.
def minim_i_maxim(numeros):
    minim = numeros[0]
    maxim = numeros[0]
    for i in numeros:
        if i < minim:
            minim = i
        elif i > maxim:
            maxim = i
    return [maxim, minim]

max, min = minim_i_maxim([2,4,6,-8,3,35,65,39])
print(f"El màxim es: {max} i el mínim: {min}")


# Exercici 10: Palíndrom
# Crea una funció es_palindrom(text) que retorni True si una paraula es llegeix igual d'esquerra a dreta
# que de dreta a esquerra (ignorant majúscules i minúscules), i False en cas contrari.
def es_palindrom(text):
    txet = text[::-1]
    if txet == text:
        return True
    else: return False

text = input("Insereix un text: ")
print(es_palindrom(text))
