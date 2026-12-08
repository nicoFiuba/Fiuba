"""
GREEDY

Explicacion de la solucion: la estrategia consiste en ordenar de mayor a menor segun su ratio (frecuencia/longitud) para asi poder minimizar el tiempo de lectura. Es greedy porque en cada iteracion toma una decision:
- Localmente optima: siempre elige el de mayor ratio
- Factible: cumple con lo pedido
- Irrevocable: una vez tomada la decision, no hay marcha atras

PSEUDOCODIGO
"""

def minimizar_lectura(archivos):

    archivos.sort(key=lambda x: x.frecuencia/x.longitud, reverse=True)

    tiempo_actual = 0
    tiempo_total = 0
    orden_final = []

    for archivo in archivos:
        tiempo_actual += archivo.longitud
        tiempo_total += archivo.frecuencia * tiempo_actual
        orden_final.append(archivo)

    return orden_final, tiempo_total

"""
ANALISIS DE COMPLEJIDAD
- Temporal: ordenar la lista toma O(N*log(N)) mientras que recorrerla toma O(N). Por lo tanto, la complejidad es O(N *log(N))
- Espacial: O(N) para almacenar el orden final

DEMOSTRACION DE OPTIMALIDAD
Se demuestra mediante el argumento de la sustitucion, ya que si una solucion ordena diferente a la de greedy, significa que en algun momento un archivo de menor ratio va a leerse antes de otro y por ende si intercambiamos esos archivos, podemos minimizar el tiempo de lectura y llegar a la solucion mas optima posible (es lo que hace greedy)

EJEMPLO
Archivos = [(A, f = 10, l = 2), (B, f = 5, l = 5), (C, f = 8, l = 4)]
Orden por ratio = [(A, 5), (C, 2), (B, 1)]

Leer A toma 2" y como se lee 10 veces, el tiempo total es 10 * 2 = 20"
Para leer C tengo que esperar 2" y leer toma 4", por lo tanto, leer C toma 6" y como se lee 8 veces, el tiempo total es 20" + 8 * 6 = 20" + 48" = 68"
Para leer B tengo que esperar 6" y leer toma 5", por lo tanto, leer B toma 11" y como se lee 5 veces, el tiempo total es 68" + 5 * 11" = 68" + 55" = 123"
Tiempo total = 123"

Si ordenamos diferente, ponele que B -> C -> A
Leer B toma 5" y como se lee 5 veces, el tiempo total es 5 * 5 = 25"
Para leer C tengo que esperar 5" y leer toma 4", por lo tanto, leer C toma 9" y como se lee 8 veces, el tiempo total es 25" + 8 * 9" = 25" + 72" = 97"
Para leer A tengo que esperar 9" y leer toma 2", por lo tanto, leer A toma 11" y como se lee 10 veces, el tiempo total es 97" + 10 * 11" = 97" + 110" = 207"
Tiempo total = 207"
"""


""" 
BUSQUEDA EXHAUSTIVA

Exlicacion de la solucion: la estrategia consiste en aplicar una restriccion y si no la cumple, volver para atras y buscar otra alternativa.

Estructura del arbol de estados:
- NODO: es la contraseña parcial representada como una lista
- RAMAS: son los caracteres posibles que se pueden agregar a la contraseña
- HOJA: la contraseña parcial alcanzo la longitud final
- PODA: la contraseña parcial no cumple con las restricciones

PSEUDOCODIGO
"""

def generar_contraseña(contraseña_actual, longitud_final, suma_maxima, caracteres_posibles):

    if len(contraseña_actual) == longitud_final and es_valida(contraseña_actual, suma_maxima):
        return 1
    elif len(contraseña_actual) == longitud_final:
        return 0
    
    contraseñas_validas = 0
    for caracter in caracteres_posibles:
        if caracter_valido(contraseña_actual, caracter, suma_maxima):

            contraseña_actual.append(caracter)

            contraseñas_validas += generar_contraseña(contraseña_actual, longitud_final, suma_maxima, caracteres_posibles)

            contraseña_actual.pop()

    return contraseñas_validas

"""
ANALISIS DE COMPLEJIDAD
- Temporal: en el peor de los casos, el algoritmo explora y valida todas las combinaciones posibles de caracteres. Por lo tanto, la complejidad es O(13^N)
- Espacial: O(N) ya que es el call stack de la recursión

EJEMPLO
- Entrada: longitud_final = 2, suma_maxima = 1, caracteres_posibles = ['a', '1'].
- Ejecución:
    - Estado inicial: contraseña_actual = []. Probamos los caracteres disponibles.
    - Rama 1: agregamos 'a' => contraseña_actual = ['a']
    - Rama 1.a: agregamos 'a' => contraseña_actual = ['a', 'a']. Como se repite el mismo carácter consecutivo, se poda la rama
    - Rama 1.b: desde ['a'] agregamos '1' => contraseña_actual = ['a', '1']. La contraseña cumple con lo pedido => sumamos la contraseña al contador y volvemos al estado inicial
    - Rama 2: agregamos '1' => contraseña_actual = ['1'].
- Resultado: el algoritmo avanza y retrocede hasta explorar todas las opciones posibles.
"""


""" 
REDES DE FLUJO

Explicacion y modelado: estamos ante un problema de asignacion, el cual lo vamos a resolver mediante el algoritmo de flujo maximo. Para ello, vamos a modelar el problema como un grafo dirigido, en donde:

- NODOS: una fuente S, un sumidero T, un nodo para cada curso y un nodo para cada par (franja horaria, aula)

- ARISTAS:
    S -> nodo_curso (capacidad = 1) porque cada curso se da una sola vez
    nodo_curso -> nodo_(franja, aula) (capacidad = 1) solamente si el curso puede dictarse en esa franja horaria y el aula tiene la capacidad suficiente para los inscriptos del curso (si esto no sucede, no se agrega la arista)
    nodo_(franja, aula) -> T (capacidad = 1) porque un aula puede dictar una clase por franja horaria

PSEUDOCODIGO
"""

def asignar_clases(cursos, franjas, aulas):
    
    grafo = GrafoDirigido()
    franjas_validas = set(franjas)

    for franja in franjas:
        for aula, capacidad in aulas:
            grafo.agregar_arista((franja, aula), 'T', 1)

    for curso, inscriptos, franjas_curso in cursos:
        grafo.agregar_arista('S', curso, 1)
        for franja in franjas_curso:
            if franja in franjas_validas:
                for aula, capacidad in aulas:
                    if capacidad >= inscriptos:
                        grafo.agregar_arista(curso, (franja, aula), 1)

    flujo_maximo, grafo_residual = ford_fulkerson(grafo, 'S', 'T')

    if flujo_maximo == len(cursos):
        asignaciones = []
        for curso, inscriptos, franjas_curso in cursos:
            for franja, aula in grafo.vecinos(grafo_residual, curso):
                if grafo_residual.peso_arista((franja, aula), curso) == 1:
                    asignaciones.append((curso, franja, aula))
        return True, asignaciones
    else:
        return False, []

"""
ANALISIS DE COMPLEJIDAD
- Temporal:
    - Cada franja toma un aula y cada curso toma una franja y un aula, por lo tanto, armar la red toma O(F * A + C * F * A) = O(C * F * A)
    - V' tiene 2 (fuente y sumidero) + C + F * A nodos, por lo tanto, O(C + F * A)
    - E' tiene C + F * A + C * F * A aristas, por lo tanto, O(C * F * A)
    - Al usar Edmonds-Karp, la complejidad teorica es O(V' * E'^2), por lo tanto trayendolo a nuestra red, nos queda O((C + F * A) * (C * F * A)^2)

- Espacial: O(V' + E') para almacenar el grafo, por lo tanto O(C * F * A)

EJEMPLO
Cursos = [("TDA", 20, {"Lunes a la noche"})]
Franjas = ["Lunes a la noche"]
Aulas = [("Aula 1", 25)]

Red
S -> TDA con capacidad 1
TDA -> ("Lunes a la noche", "Aula 1") con capacidad 1
("Lunes a la noche", "Aula 1") -> T con capacidad 1

Camino
S -> TDA -> ("Lunes a la noche", "Aula 1") -> T (Flujo máximo = 1)

Como el flujo máximo es 1 y el total de cursos es 1, todos los cursos quedan asignados. Por lo tanto, la salida es (True, [("TDA", "Lunes a la noche", "Aula 1")])
"""

"""
PROGRAMACION DINAMICA

Explicacion: voy a usar una matriz OPT  de tamaño (N + 1) * (S + 1). La celda OPT[i][j] indica si es posible formar la suma j usando los primeros i socios. Para calcular OPT[i][j], tenemos dos opciones: incluir o no incluir al socio, y si alguna de las dos opciones es verdadera, entonces OPT[i][j] es verdadero.

Relacion de recurrencia:
- Caso base:
    - OPT[0][0] = True ya que sin socios la deuda es 0
    - OPT[0][j] = False para j > 0 ya que sin socios no puede haber deuda

- Caso recursivo (i > 0 y j >= 0):
    - Si deuda[i - 1] > j, entonces OPT[i][j] = OPT[i - 1][j] ya que no podemos incluir al socio
    - Si deuda[i - 1] <= j, entonces OPT[i][j] = OPT[i - 1][j] or OPT[i - 1][j - deuda[i - 1]] ya que podemos incluir o no al socio

Pseudocódigo
"""

def pago_deuda(deudas, S):

    n = len(deudas)
    OPT = []
    for i in range(n + 1):
        OPT.append([False] * (S + 1))
    OPT[0][0] = True

    for i in range(1, n + 1):
        deuda = deudas[i - 1]
        for j in range(S + 1):
            OPT[i][j] = OPT[i - 1][j]
            if deuda <= j and OPT[i - 1][j - deuda]:
                OPT[i][j] = True

    if not OPT[n][S]:
        return []

    socios_seleccionados = []
    restante = S
    i = n
    while i > 0:
        deuda = deudas[i - 1]
        if restante >= deuda and OPT[i - 1][restante - deuda]:
            socios_seleccionados.append(i - 1)
            restante -= deuda
        i -= 1

    socios_seleccionados.reverse()

    return socios_seleccionados

"""
ANALISIS DE COMPLEJIDAD
- Temporal: armar la matriz OPT toma O(N * S) ya que recorremos N socios y S posibles sumas mientras que la reconstrucción de la solución toma O(N). Por lo tanto, la complejidad total es O(N * S).

- Espacial: O(N * S) para almacenar la matriz OPT.

EJEMPLO:
deudas = [3, 4] (índice 0: deuda 3, índice 1: deuda 4), S = 4

OPT[0][0] = True
OPT[0][1] = False
OPT[0][2] = False
OPT[0][3] = False
OPT[0][4] = False

OPT[1][0] = OPT[i - 1][j] = OPT[1 - 1][0] = OPT[0][0] = True
OPT[1][1] = OPT[i - 1][j] = OPT[1 - 1][1] = OPT[0][1] = False
OPT[1][2] = OPT[i - 1][j] = OPT[1 - 1][2] = OPT[0][2] = False
OPT[1][3] = OPT[i - 1][j] or OPT[i - 1][j - deuda] = OPT[1 - 1][3] or OPT[1 - 1][3 - 3] = OPT[0][3] or OPT[0][0] = False or True = True
OPT[1][4] = OPT[i - 1][j] or OPT[i - 1][j - deuda] = OPT[1 - 1][4] or OPT[1 - 1][4 - 3] = OPT[0][4] or OPT[0][1] = False or False = False

OPT[2][0] = OPT[i - 1][j] = OPT[2 - 1][0] = OPT[1][0] = True
OPT[2][1] = OPT[i - 1][j] = OPT[2 - 1][1] = OPT[1][1] = False
OPT[2][2] = OPT[i - 1][j] = OPT[2 - 1][2] = OPT[1][2] = False
OPT[2][3] = OPT[i - 1][j] = OPT[2 - 1][3] = OPT[1][3] = True
OPT[2][4] = OPT[i - 1][j] or OPT[i - 1][j - deuda] = OPT[2 - 1][4] or OPT[2 - 1][4 - 4] = OPT[1][4] or OPT[1][0] = False or True = True

Reconstrucción desde restante = 4, i = 2:
- i = 2 (deuda = 4):
    restante >= deuda and OPT[i - 1][restante - deuda] => 4 >= 4 and OPT[2 - 1][4 - 4] = OPT[1][0] = True => socios_seleccionados.append(i - 1) = [1] 
    restante = restante - deuda = 4 - 4 = 0, i = 1
- i = 1 (deuda = 3):
    restante >= deuda => 0 >= 3 = False => no entra
- i = 0

Invertimos: socios_seleccionados = [1]. El depósito de $4 corresponde al socio en el índice 1.
"""

""" 
CLASES DE COMPLEJIDAD

EXPLICACIÓN: para probar que el problema de vigilancia del depósito es NP-Completo, tenemos que demostrar dos cosas:

1) Pertenece a NP: dado un certificado, podemos verificar en tiempo polinomial que todo pasillo tenga un guardia en algun extremo, que el costo total sea a lo sumo C y que la seguridad total sea al menos X.

2) Pertenece a NP-Hard: reducimos desde Vertex Cover (VC). Para eso, creamos una sala con costo 1 y seguridad 1 por cada vertice, un pasillo por cada arista y fijamos el presupuesto C = k y la seguridad mínima X = k. Si la caja negra nos devuelve una ubicacion valida con costo <= k y seguridad >= k => significa que hay un Vertex Cover con tamaño de a lo sumo k en el grafo original.

PSEUDOCÓDIGO
"""

def vertex_cover(grafo, k):

    salas = []
    pasillos = []

    for nodo in grafo.nodos():
        salas.append((nodo, 1, 1))

    for origen, destino in grafo.aristas():
        pasillos.append((origen, destino))

    return caja_negra(salas, pasillos, k, k)

"""
ANÁLISIS DE COMPLEJIDAD

- Temporal: crear las salas toma O(V) mientras que crear los pasillos toma O(E), por lo tanto la complejidad es O(V + E), lo cual es polinomial. Ademas como hay una única llamada a la caja negra, la reduccion es polinomial, por lo tanto pertenece a NP y por ende queda demostrado formalmente que el problema es NP-Completo.

- Espacial: O(V + E) para almacenar las salas y los pasillos.

EJEMPLO
- Entrada Original: grafo G con 3 nodos (A, B, C), 2 aristas (A, B) y (B, C), y buscamos un Vertex Cover de tamaño K = 1
- Reducción: creamos salas A, B, C con costo 1 y seguridad 1, pasillos (A, B) y (B, C), con C = 1 y X = 1
- Llamada: caja_negra(salas, pasillos, 1, 1)
- Resultado: si la caja negra devuelve True, entonces el grafo original G tiene un Vertex Cover de tamaño a lo sumo 1.
"""
