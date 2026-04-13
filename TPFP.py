import random
from random import seed
from random import sample
from random import randint
random.seed(42)
'''
SECCION DECLARATIVA
Descripción: Realizamos tres escenarios en los que buscamos las  claves y comparamos cuál 
de las dos búsquedas es más eficiente para cada caso.
Casos de prueba:
Escenario A:
Para 5000:
La más eficiente va a ser interpolación ya que los datos estan distribuidos de manera
lo que hace que se pueda estimar mejor la posición.
Interpolación: 3.564
Binaria: 11.308
Escenario B:
Para 4000: 
La más eficiente va a ser binaria, esto es debido a que en este caso ya no se depende de la
distribución de los datos porque no estan distribuidos de manera uniforme.
Interpolación: 30.534
Binaria: 10.924
Escenario C:
Para 8000:
La más eficiente va a ser binaria, esto va a depender del cluster que estemos utilizando. 
Interpolación: 18.336
Binaria: 11.908
Recursos:
n(int): Variable que almacena la cantidade elementos para la muestra.
datosA, datosB, datosC(int): Variables que almacenan las listas ordenadas. 
claves_a_buscarA, claves_a_buscarB, claves_a_buscarC(int): Variables que almacenan
las claves creadas de manera aleatoria. 
total_binariaA, total_binariaB, total_binariaC, total_interpolacionA, total_interpolacionB, 
total_interpolacionC(float): Variables que almacenan la suma total de comparaciones. 
valsB, valsC(int): Variables que almacenan números aleatorios no duplicados.
centros(int): Variable que almacena una lista de valores especificos para después poder 
utilizar el cluster.
Funciones:
busqueda_interpolacion(), busqueda_binaria(): Funciones que se van a utilizar para realizar
la búsqueda de las claves, en una cierta cantidad de  pasos, para luego ser comparadas y verificar
cuál de las dos es más eficiente en dichos escenarios. 
'''
#SECCION DEFINICION DE FUNCIONES
def busqueda_interpolacion(datos, clave, contar = False):
    '''
    SECCIÓN DECLARATIVA
    Descripción: Buscamos la  clave en la secuencia datos usando
        interpolación para aproximar la posición.
    Precondición: datos está ordenado de menor a mayor y contiene valores
        numéricos.
    Postcondición: retorna el índice i tal que datos[i] == clave,
        o -1 si clave no pertenece a datos.
    '''

    # SECCIÓN ALGORÍTMICA 
    #Prologo: Definir region de busqueda
    izq = 0
    der = len(datos) - 1
    comparaciones = 0
    #Resolucion: Comparar la clave con los datos de la izquierda y si es mayor descartarlos, con los datos de la derecha es analogo.

    while izq <= der and datos[izq] <= clave <= datos[der]:
        comparaciones += 1
        # Evitar división por cero cuando todos los valores son iguales
        if datos[izq] == datos[der]:
            if datos[izq] == clave:
                return comparaciones if contar else izq
            else:
                return  comparaciones if contar else -1

        # Estimar posición por interpolación 
        pos = izq + (clave - datos[izq]) * (der - izq) // (datos[der] - datos[izq])

        if datos[pos] == clave:
            return  comparaciones if contar else pos #Devuelve el indice o las comparaciones
        elif datos[pos] < clave:
            izq = pos + 1
        else:
            
            der = pos - 1
    #Resultado: La region quedo vacia.
    return  comparaciones if contar else -1

def busqueda_binaria(datos, clave, contar = False):
    '''
    SECCIÓN DECLARATIVA
    Descripción: Buscamos las claves en la secuencia datos
        usando búsqueda binaria.
    Precondición: datos está ordenado de menor a mayor.
    Postcondición: retorna el índice i tal que datos[i] == clave,
        o -1 si clave no pertenece a datos.
    '''

    # SECCIÓN ALGORÍTMICA
    # Prólogo: definir la región de búsqueda
    izq = 0
    der = len(datos) - 1
    comparaciones = 0

    # Resolución: dividir la región a la mitad en cada paso
    while izq <= der:
        comparaciones += 1
        medio = (izq + der) // 2
        if datos[medio] == clave:
            return  comparaciones if contar else medio  # Devuelve cantidad de comparaciones o el indice.
        elif clave < datos[medio]:
            der = medio - 1      #descartar mitad derecha
        else:
            izq = medio + 1    # descartar mitad izquierda    
      
    # Epílogo: la región quedó vacía (izq > der)
    return  comparaciones if contar else -1

# SECCION ALGORTIMICA PRINCIPAL     
n = 10000
contar = True
#1) PROLOGO ESCENARIO A: 
#Escenario A
datosA = sorted(random.sample(range(1, 100001), n)) #Crea número aleatoriamente.
claves_a_buscarA = random.sample(datosA, 500)
total_binariaA = 0
total_interpolacionA = 0

# 2) DESARROLLO:
for c in claves_a_buscarA:
    total_interpolacionA += busqueda_interpolacion(datosA, c, contar = True)
for c in claves_a_buscarA:
    total_binariaA += busqueda_binaria(datosA,c, contar = True)

#3) EPILOGO:
if contar: #Cuenta la cantidad de comparaciones si no muestra el indice.
 print(f'El promedio de comparaciones para el escenario A en interpolacion es:{total_interpolacionA / 500}')
 print(f'El promedio de comparaciones para el escenario A en binaria es: {total_binariaA / 500}')
else:
    print(f'El indice de interpolación es: {total_interpolacionA}')
    print(f'El indice de binaria es: {total_binariaA}')
if total_interpolacionA > total_binariaA:
    print("La mas eficiente es busqueda binaria")
else:
    print("La mas eficiente es busqueda por interpolacion")

# 1) PROLOGO ESCENARIO B:
#Escenario B
valsB = set()
total_binariaB = 0
total_interpolacionB = 0
while len(valsB) < n:
 valsB.add(int(random.expovariate(1) * 10000))
datosB = sorted(valsB)
claves_a_buscarB = random.sample(datosB, 500)

# 2) DESARROLLO:
for c in claves_a_buscarB:
    total_interpolacionB += busqueda_interpolacion(datosB, c, contar = True)
for c in claves_a_buscarB:
    total_binariaB += busqueda_binaria(datosB,c, contar = True)

#3) EPILOGO:

if contar:
 print(f'El promedio de comparaciones para el escenario B en interpolacion es:{total_interpolacionB / 500}')
 print(f'El promedio de comparaciones para el escenario B en binaria es: {total_binariaB / 500}')
else:
    print(f'El indice de interpolación es: {total_interpolacionB}')
    print(f'El indice de binaria es: {total_binariaB}')
if total_interpolacionB > total_binariaB:
    print("La mas eficiente es busqueda binaria")
else:
    print("La mas eficiente es busqueda por interpolacion")

# 1) PROLOGO ESCENARIO C:
#Escenario C
centros = [5000, 25000, 50000, 75000, 95000]
valsC = set()
total_binariaC = 0
total_interpolacionC = 0

# 2) DESARROLLO:
for c in centros:
 cluster = set()
 while len(cluster) < n // 5:
    cluster.add(random.randint(c - 2500, c + 2500))
    valsC |= cluster
datosC = sorted(valsC)
claves_a_buscarC = random.sample(datosC, 500)
for c in claves_a_buscarC:
    total_interpolacionC += busqueda_interpolacion(datosC, c, contar = True)
for c in claves_a_buscarC:
    total_binariaC += busqueda_binaria(datosC,c, contar = True)

# 3) EPILOGO:
if contar:
 print(f'El promedio de comparaciones para el escenario C en interpolacion es:{total_interpolacionC / 500}')
 print(f'El promedio de comparaciones para el escenario C en binaria es: {total_binariaC / 500}')
else:
    print(f'El indice de interpolación es: {total_interpolacionC}')
    print(f'El indice de binaria es: {total_binariaC}')
if total_interpolacionC > total_binariaC:
    print("La mas eficiente es busqueda binaria")
else:
    print("La mas eficiente es busqueda por interpolacion")