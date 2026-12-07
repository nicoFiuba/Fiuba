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
