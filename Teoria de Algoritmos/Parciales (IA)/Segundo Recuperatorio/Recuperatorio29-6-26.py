"""
GREEDY

Explicacion: la estrategia consiste en ordenar de menor a mayor a los camiones segun su tiempo de inicio. Es Greedy porque en cada iteracion, toma una decision:
- Localmente optima: siempre elijo al que empieza antes
- Factible: cumple con las restricciones del problema
- Irrevocable: una vez tomada la decision, no hay marcha atras

PSEUDOCODIGO
"""
import heapq

def asignar_muelles(camiones, k):

    camiones.sort(key=lambda x: x.inicio)

    camiones_muelle = []
    cantidad_muelles = 0

    for camion in camiones:
        while camiones_muelle and camiones_muelle[0] <= camion.inicio:
            heapq.heappop(camiones_muelle)

        heapq.heappush(camiones_muelle, camion.final)

        while len(camiones_muelle) > cantidad_muelles * k:
            cantidad_muelles += 1

    return cantidad_muelles


""" 
ANALISIS DE COMPLEJIDAD
- Temporal: ordenar la lista toma O(N log(N)) e insertar y extraer del Heap toma O(log(N)). Por lo tanto, la comlejidad final es O(N log(N))

- Espacial: O(N) para almacenar los camiones en el muelle.

ANALISIS DE OPTIMALIDAD: se demuestra mediante el argumento del absurdo ya que si el algoritmo se ve obligado a habilitar M muelles significa que en determinado momento hay mas camiones de lo que el muelle puede soportar. Por lo tanto es imposible atender a N camiones en menos de M muelles, el algoritmo es optimo.

EJEMPLO
- Entrada: Camiones con (inicio, final): Camión 1 = (1, 4), Camión 2 = (2, 5), Camión 3 = (3, 6). Capacidad por muelle k = 2. (Ya ordenados por inicio).
- Ejecución:
    - C1(1, 4): Heap vacío. Se habilita muelle 1. Heap = [4] 
    - C2(2, 5): inicio (2) < Heap[0] (4). No sale nadie. Se inserta 5. Heap = [4, 5] (2 activos <= 2). Sigue 1 muelle.
    - C3(3, 6): inicio (3) < Heap[0] (4). No sale nadie. Se inserta 6. Heap = [4, 5, 6] (3 activos > 2). Se habilita muelle 2 (capacidad 4).
- Resultado: Se utilizan 2 muelles en total.
"""

"""
PROGRAMACIÓN DINÁMICA

Explicacion: voy a usar una matriz OPT de tamaño C (campamentos) * D (dias), donde las filas "i" representan el campamento i y las columnas "j" representan los dias que estoy en el campamento. La celda OPT[i][j] guardará el costo mínimo para llegar al campamento i en j dias. Para calcular OPT[i][j], sumamos el costo minimo de los campamentos previos + el costo del trayecto

RELACION DE RECURRENCIA:
- Caso base (día 0):
OPT[0][0] = 0 ya que en el dia 0 estoy en la base
OPT[i][0] = float('inf') ya que no se puede llegar a otro campamento en 0 dias

- Caso recursivo (día j > 0):
OPT[i][j] = min(OPT[p][j-1] + costo_trayecto[p][i]) donde p representa los campamentos previos a i

PSEUDOCÓDIGO
"""

def minimizar_costo(costo_trayecto, C, D, cumbre):

    OPT = []
    for campamento in range(C):
        OPT.append([float('inf')] * (D + 1))

    OPT[0][0] = 0

    for dia in range(1, D + 1):
        for campamento in range(C):
            for previo in range(C):
                costo_sendero = OPT[previo][dia - 1] + costo_trayecto[previo][campamento]
                
                if costo_sendero < OPT[campamento][dia]:
                    OPT[campamento][dia] = costo_sendero
    
    mejor_costo = float('inf')
    for dia in range(D + 1):
        if OPT[cumbre][dia] < mejor_costo:
            mejor_costo = OPT[cumbre][dia]

    return mejor_costo

"""
ANALISIS DE COMPLEJIDAD
- Temporal: crear la matriz O(C * D), recorrerla O(C * D * C) = O(C² * D) y buscar el minimo toma O(D). Por lo tanto, la complejidad final es O(C² * D)

- Espacial: O(C * D) para almacenar los valores de OPT.

EJEMPLO: supongamos C = 3 campamentos (0: Base, 1, 2: Cumbre), D = 2 días, con costos directos:
0 -> 1 = 4
0 -> 2 = 10
1 -> 2 = 3
(resto de trayectos directos: inf)

Caso base (Día 0):
OPT[0][0] = 0

Día 1:
OPT[1][1] = min(OPT[i][j], OPT[previo][j - 1] + costo_trayecto[previo][i]) = min(OPT[1][1], OPT[0][0] + costo_trayecto[0][1]) = min(inf, 0 + 4) = min(inf, 4) = 4
OPT[2][1] = min(OPT[i][j], OPT[previo][j - 1] + costo_trayecto[previo][i]) = min(OPT[2][1], OPT[0][0] + costo_trayecto[0][2]) = min(inf, 0 + 10) = min(inf, 10) = 10

Día 2:
OPT[2][2] = min(OPT[i][j], OPT[previo][j - 1] + costo_trayecto[previo][i]) = min(OPT[2][1], OPT[1][1] + costo_trayecto[1][2]) = min(10, 4 + 3) = min(10, 7) = 7

Resultado final:
min(OPT[2][0], OPT[2][1], OPT[2][2]) = min(inf, 10, 7) = 7. El costo mínimo es 7.
"""

""" 
REDES DE FLUJO

Explicacion y modelado: estamos ante un problema de asignacion, el cual lo vamos a resolver mediante el algoritmo de flujo maximo. Para ello, vamos a modelar el problema como un grafo dirigido, en donde:

- NODOS: una fuente S, un sumidero T, un nodo para cada antena y un nodo para cada dispositivo

- ARISTAS:
S -> nodo antena (capacidad = capacidad antena) ya que puede conectarse con hasta t dispositivos
nodo antena -> nodo dispositivo (capacidad = 1) ya que un dispositivo solo puede conectarse a una antena
nodo dispositivo -> T (capacidad = 1) ya que cada dispositivo se conecta a una sola antena

PSEUDOCÓDIGO
"""

def conectar_dispositivos(antenas, dispositivos, tecnologias):

    grafo = GrafoDirigido()

    for antena in antenas:
        grafo.agregar_arista("S", antena, antena.capacidad)

    for dispositivo in dispositivos:
        grafo.agregar_arista(dispositivo, "T", 1)

    for antena in antenas:
        for dispositivo in dispositivos:
            distancia = calcular_distancia(antena, dispositivo)

            if distancia <= antena.cobertura and tecnologia_compartida(antena, dispositivo, tecnologias):
                grafo.agregar_arista(antena, dispositivo, 1)

    flujo_maximo, grafo_residual = ford_fulkerson(grafo, "S", "T")

    if flujo_maximo == len(dispositivos):
        pares = []
        
        for antena in antenas:
            for dispositivo in dispositivos:
                if flujo(grafo_residual, antena, dispositivo) > 0:
                    pares.append((dispositivo, antena))
        
        return pares
    else:
        return "No se pueden conectar todos los dispositivos"

"""
ANÁLISIS DE COMPLEJIDAD
- Temporal:
    - Armar la red toma O(A * D) donde A son las antenas y D los dispositivos
    - V' tiene 2 (fuente y sumidero) + A + D nodos. Por lo tanto, O(A + D)
    - E' tiene A + D + A * D (tecnologias) aristas. Por lo tanto, O(A * D)
    - Al usar Edmonds-Karp, la complejidad teorica es O(V' * E'²). Por lo tanto, trayendolo a nuestra red, queda O((A + D) * (A * D)²) = O((A + D) * A² * D²) = O((A³ + A² * D) * D²) = O(A³ * D² + A² * D³)
    - Recuperar los pares de antena y dispositivo conectados toma O(A * D) pero al ser < Edmond-Karps, no afecta la complejidad final.

- Espacial: O(V' + E') para almacenar el grafo. Por lo tanto, O((A + D) + (A * D)) = O(A + D + A * D) = O(A * D)

EJEMPLO

Antenas con capacidades = [('A1', 1), ('A2', 2)]
Dispositivos = ['D1', 'D2']
Compatibles (tecnología en común y distancia <= cobertura) = [('A1', 'D1'), ('A1', 'D2'), ('A2', 'D2')]

Red
S -> A1 (capacidad 1)
S -> A2 (capacidad 2)
A1 -> D1 (capacidad 1)
A1 -> D2 (capacidad 1)
A2 -> D2 (capacidad 1)
D1 -> T (capacidad 1)
D2 -> T (capacidad 1)

Camino
1) S -> A1 -> D1 -> T
2) S -> A2 -> D2 -> T

Como el flujo máximo es 2, y la cantidad de dispositivos es 2, entonces se pueden conectar todos los dispositivos. Pares: [('D1', 'A1'), ('D2', 'A2')].
"""

"""
BUSQUEDA EXHAUSTIVA

Explicacion: la estrategia consiste en aplicar restricciones y un record para que cuando se supere el record o se incumpla con alguna restriccion, podamos la rama y volvemos para atras a seguir buscando otras alternativas.

ESTRUCTURA DEL ARBOL DE ESTADOS
- NODOS: es el estado actual del recorrido representado por la tupla (ubicacion_actual, ubicaciones_visitadas, costo_acumulado)
- RAMAS: son las posibles ubicaciones a las que puedo ir desde la ubicacion actual
- HOJAS: volvimos al deposito luego de haber visitado todas las ubicaciones
- PODA: tenemos dos podas posibles:
    - PODA POR VALIDEZ: si la ubicacion ya fue visitada o incumplimos una restriccion
    - PODA POR COTA: como se busca minimizar, si el costo actual + costo minimo de las ubicaciones restantes es mayor igual que nuestro record

PSEUDOCÓDIGO
"""

RECORD = float('inf')
MEJOR_RUTA = []

def branch_and_bound(ubicacion_actual, ubicaciones_visitadas, costo_acumulado, matriz_costos, precedencias):

    global RECORD, MEJOR_RUTA

    n = len(matriz_costos)
    deposito = 0

    cota = costo_acumulado + estimar_costo(ubicaciones_visitadas, matriz_costos)
    if cota >= RECORD:
        return

    if len(ubicaciones_visitadas) == n:
        costo_total = costo_acumulado + matriz_costos[ubicacion_actual][deposito]

        if costo_total < RECORD:
            RECORD = costo_total
            MEJOR_RUTA = ubicaciones_visitadas.copy() + [deposito]

        return

    for proxima_ubicacion in range(n):

        if proxima_ubicacion not in ubicaciones_visitadas and cumple_precedencias(proxima_ubicacion, ubicaciones_visitadas, precedencias):
            ubicaciones_visitadas.append(proxima_ubicacion)

            nuevo_costo = costo_acumulado + matriz_costos[ubicacion_actual][proxima_ubicacion]

            branch_and_bound(proxima_ubicacion, ubicaciones_visitadas, nuevo_costo, matriz_costos, precedencias)

            ubicaciones_visitadas.pop()

"""
ANÁLISIS DE COMPLEJIDAD
- Temporal: en el peor de los casos, la cota no logra podar ninguna rama, por lo tanto O(N!). Ademas por cada nodo tenemos que calcular la cota que toma O(N), por lo tanto tenemos una complejidad de O(N * N!)

- Espacial: O(N) ya que es el call stack de la recursion

EJEMPLO
- Entrada: depósito = 0, 3 sucursales (1, 2, 3) y precedencia [(1, 2)] (1 debe visitarse antes que 2). RECORD inicial = infinito.
Costos relevantes:
0 -> 1 = $4,
0 -> 2 = $2,
0 -> 3 = $10,
1 -> 2 = $5,
1 -> 3 = $3,
2 -> 3 = $3,
3 -> 1 = $7,
3 -> 2 = $8,
3 -> 0 = $4.

- Ejecución:
    - Rama 1 (Solución): salimos de 0 a 1 (costo 4), vamos a 2 (costo actual + costo = 4 + 5 = 9), luego a 3 (costo actual + costo = 9 + 3 = 12) y volvemos a 0 (costo actual + costo = 12 + 4 = 16). Llegamos a la hoja con costo total 16. Actualizamos RECORD = 16 y MEJOR_RUTA = [0, 1, 2, 3, 0].
    - Rama 2 (Poda por validez): desde 0 intentamos ir directo a 2, pero se incumple la precedencia (1 aún no fue visitada), por lo que se poda la rama.
    - Rama 3 (Poda por cota): salimos de 0 a 3 (costo actual = 10). Las ubicaciones no visitadas son 1 y 2 y por precedencia, como 1 se tiene que visitar antes que 2, vamos a 1. Calculamos la cota: costo actual (10) + costo mínimo (3 -> 1 + 1 -> 2 + 2 -> 3 + 3 -> 0) = 10 + (7 + 5 + 3 + 4) = 10 + 19 = 29. Como 29 es mayor que nuestro RECORD (16), se poda la rama. 
- Resultado: finaliza la exploración y la respuesta es la ruta [0, 1, 2, 3, 0] con un costo total de 16.
"""

"""
CLASES DE COMPLEJIDAD

EXPLICACIÓN: para probar que el problema es NP-Completo, tenemos que demostrar dos cosas:

1) Pertenece a NP: dado un certificado (la asignación de departamentos y un subconjunto S de vértices), podemos verificar en tiempo polinomial que |S| <= p, que no hay conflictos en el departamento y que cada conflicto involucra al menos un empleado de S.

2) Pertenece a NP-Hard: reducimos desde K-Coloreo de grafos con K >= 3. Para eso, usamos el mismo grafo y fijamos p = |V|, de modo tal que el problema queda reducido a ver si existe un K-Coloreo válido del grafo ya que la segunda condición se cumple trivialmente.

PSEUDOCÓDIGO
"""

def reorganizacion_posible(grafo, k, p):
    p_reducido = len(grafo.nodos())

    return caja_negra(grafo, k, p_reducido)

"""
ANÁLISIS DE COMPLEJIDAD
- Temporal: la transformación toma O(1) ya que solo calculamos p = |V|. Traducir la respuesta de la única llamada a la caja negra toma O(1). Como la reducción toma tiempo estrictamente polinomial y el problema de decisión pertenece a NP, queda demostrado formalmente que el problema es NP-Completo.

- Espacial: O(1) ya que no se crean estructuras adicionales.

EJEMPLO
- Entrada original: grafo G con 3 empleados (A, B, C) en conflicto entre sí ((A,B), (B,C), (A,C)) y k = 3 departamentos (desde 3-Coloreo).
- Reducción: fijamos p = |V| = 3 (se cita a los 3 empleados).
- Llamada: caja_negra(G, 3, 3)
- Resultado: si la caja negra devuelve True, existe un 3-coloreo válido y, como todos los empleados están citados, la reorganización es posible.
"""
