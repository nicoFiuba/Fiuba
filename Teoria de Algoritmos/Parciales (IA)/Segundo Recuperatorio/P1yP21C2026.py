"""
GREEDY

Explicacion: la estrategia consiste en ordenar los pedidos de mayor a menor segun su ratio (prioridad/tiempo). Es Greedy porque en cada iteracion toma una decision:
- Localmente optima: siempre elige el pedido con mayor ratio
- Factible: cumple con las restricciones del problema
- Irrevocable: una vez tomada la decision, no hay marcha atras

PSEUDOCODIGO
"""

def asignar_pedidos(pedidos):

    pedidos.sort(key=lambda x: x.prioridad/x.tiempo, reverse=True)

    orden_final = []
    for pedido in pedidos:
        orden_final.append(pedido)

    return orden_final

"""
ANALISIS DE COMPLEJIDAD
- Temporal: reordenar los pedidos toma O(N * log(N)) mientras que recorrerlos toma O(N). Por lo tanto, la complejidad temporal es O(N * log(N)).

- Espacial: O(N) para almacenar el orden final de los pedidos.

ANALISIS DE OPTIMALIDAD: se demuestra mediante el argumento del intercambio, ya que si una solucion ordena diferente a la de Greedy, significa que en algun momento va a haber un pedido de menor ratio antes que otro, con lo cual tendriamos que intercambiarlos para asi poder minimizar el tiempo final y obtener una solucion optima (es lo que hace Greedy)

EJEMPLO
Pedidos como (pedido, prioridad, tiempo) = [(A, 4, 2), (B, 3, 1), (C, 2, 2)] y todos los pedidos tienen ai = 1.
Pedidos ordenados como (pedido, ratio) = [(B, 3), (A, 2), (C, 1)]

La B empieza en 0 y termina en 1 con prioridad 3 => 3 * (1 + 1) = 3 * 2 = 6 minutos, 
La A empieza en 1 y termina en 3 con prioridad 4 => 4 * (3 + 1) = 4 * 4 = 16 minutos,
La C empieza en 3 y termina en 5 con prioridad 2 => 2 * (5 + 1) = 2 * 6 = 12 minutos.
El tiempo total es 6 + 16 + 12 = 34 minutos.

Si ordenamos de otra manera, por ejemplo: C, A, B, el tiempo total seria:
La C empieza en 0 y termina en 2 con prioridad 2 => 2 * (2 + 1) = 2 * 3 = 6 minutos,
La A empieza en 2 y termina en 4 con prioridad 4 =>  4 * (4 + 1) = 4 * 5 = 20 minutos,
La B empieza en 4 y termina en 5 con prioridad 3 => 3 * (5 + 1) = 3 * 6 = 18 minutos.
El tiempo total es 6 + 20 + 18 = 44 minutos, que es mayor al tiempo total de la solucion Greedy.

"""

"""
PROGRAMACION DINAMICA

Expliacion: voy a usar un arreglo unidimensional OPT de tamaño N + 1, donde la celda OPT[i] guardara la ganancia maxima de la posible parada. Para calcular OPT[i] iteramos sobre todas las cuadras y nos fijamos que es mejor: poner la parada en la cuadra actual o no ponerla.
RELACION DE RECURRENCIA:
- Casos base:
    - OPT[0] = 0, la primer cuadra no tiene parada anterior
    - OPT[1] = max(OPT[i - 1], ganancias[i]) = max(OPT[1 - 1], ganancias[1]) = max(OPT[0], ganancias[1]) = max(0, ganancias[1]), la segunda cuadra puede tener parada o no 
    - OPT[2] = max(OPT[i - 1], ganancias[i]) = max(OPT[2 - 1], ganancias[2]) = max(OPT[1], ganancias[2]), la tercera cuadra puede tener parada o no

- Caso recursivo: Si i > 2 => OPT[i] = max(OPT[i - 1], ganancias[i] + OPT[i - 3])

PSEUDOCÓDIGO
"""

def maximizar_ganancia(ganancias, N):
    if N == 0:
        return 0, []

    OPT = [0] * (N + 1)
    for i in range(1, N + 1):
        if i > 2:
            OPT[i] = max(OPT[i - 1], ganancias[i] + OPT[i - 3])
        else:
            OPT[i] = max(OPT[i - 1], ganancias[i])

    paradas = []
    longitud_recorrido = N
    while N > 0:
        if N > 2:
            parada_anterior = OPT[N - 3]
        else:
            parada_anterior = 0

        if OPT[N] == ganancias[N] + parada_anterior:
            paradas.append(N)
            N -= 3
        else:
            N -= 1

    paradas.reverse()

    return OPT[longitud_recorrido], paradas

"""
ANALISIS DE COMPLEJIDAD
- Temporal: O(N) para iterar sobre las N cuadras y O(1) para comparar. Por lo tanto, la complejidad temporal es O(N).

- Espacial: O(N) para almacenar el arreglo OPT y las paradas.

EJEMPLO:
Supongamos N = 4 cuadras y ganancias = [0, 5, 8, 4, 10]

OPT[0] = 0
OPT[1] = max(OPT[i - 1], ganancias[i]) = max(OPT[1 - 1], ganancias[1]) = max(OPT[0], ganancias[1]) = max(0, 5) = 5
OPT[2] = max(OPT[i - 1], ganancias[i]) = max(OPT[2 - 1], ganancias[2]) = max(OPT[1], ganancias[2]) = max(5, 8) = 8
OPT[3] = max(OPT[i - 1], ganancias[i] + OPT[i - 3]) = max(OPT[3 - 1], ganancias[3] + OPT[3 - 3]) = max(OPT[2], ganancias[3] + OPT[0]) = max(8, 4 + 0) = max(8, 4) = 8
OPT[4] = max(OPT[i - 1], ganancias[i] + OPT[i - 3]) = max(OPT[4 - 1], ganancias[4] + OPT[4 - 3]) = max(OPT[3], ganancias[4] + OPT[1]) = max(8, 10 + 5) = max(8, 15) = 15

Vector resultante: OPT = [0, 5, 8, 8, 15].

Como la ganancia maxima es 15 y se encuentra en la cuadra 4, se agrega una parada en la cuadra 4 y se resta 3 (4 - 3 = 1). Se compara la ganancia de la cuadra 1 con la ganancia de la cuadra 0, y como la ganancia de la cuadra 1 es mayor, se agrega una parada en la cuadra 1. Por lo tanto, las paradas se encuentran en las cuadras [1, 4].
"""

"""
REDES DE FLUJO

Explicacion y modelado: estamos ante un problema de asignacion, el cual vamos a resolver mediante el algoritmo de flujo maximo. Para ello, vamos a modelar el problema como un grafo dirigido, donde:

- NODOS: una fuente S, un sumidero T, un nodo para cada centro de produccion, un nodo para cada centro de consumo y un binodo para cada deposito (entrada y salida).

- ARISTAS:
    S -> nodo_centro_produccion (capacidad p_i)
    nodo_centro_produccion -> nodo_deposito_entrada (capacidad diaria)
    nodo_deposito_entrada -> nodo_deposito_salida (capacidad c_v) 
    nodo_deposito_salida -> nodo_centro_consumo (capacidad diaria)
    nodo_centro_consumo -> T (capacidad q_j)
    

PSEUDOCODIGO
"""

def maximizar_mercaderia(centros_produccion, depositos, centros_consumo, rutas):

    grafo = GrafoDirigido()

    for centro_produccion, limite in centros_produccion:
        grafo.agregar_arista("S", centro_produccion, limite)

    for deposito, limite in depositos:
        grafo.agregar_arista(("entrada", deposito), ("salida", deposito), limite)
    
    for centro_consumo, limite in centros_consumo:
        grafo.agregar_arista(centro_consumo, "T", limite)

    for origen, destino, limite in rutas:
        grafo.agregar_arista(origen, destino, limite)

    flujo_maximo, grafo_residual = ford_fulkerson(grafo, "S", "T")
    corte_minimo = obtener_corte_minimo(grafo_residual, "S")

    return flujo_maximo, len(corte_minimo)

"""
ANALISIS DE COMPLEJIDAD
- Temporal:
    - Armar la red toma O(n + m + D + R) donde n son los centros de produccion, m los centros de consumo, D los depositos y R las rutas
    - V' tiene 2 (fuente y sumidero) + n + m + 2D (entrada y salida) nodos. Por lo tanto, O(n + m + D)
    - E' tiene n (limite) + m (limite) + D (entrada -> salida) + R (rutas) aristas. Por lo tanto, O(n + m + D + R)
    - Al usar Edmond-Karps, la complejidad teorica es de O(V' * E'²). Por lo tanto, trayendolo a nuestra red, la complejidad resultante es O((n + m + D) * (n + m + D + R)²)

- Espacial: O(V' + E') para almacenar el grafo. Por lo tanto, O((n + m + D) + (n + m + D + R)) = O(2n + 2m + 2D + R) = O (n + m + D + R)

EJEMPLO

Centros_produccion = [('P1', 10)]
Depositos = [('D1', 6)]
Centros_consumo = [('C1', 8)]
Rutas = [('P1', ('entrada', 'D1'), 10), (('salida', 'D1'), 'C1', 7)]

Red
S -> P1 (capacidad 10)
P1 -> ('entrada', 'D1') (capacidad 10)
('entrada', 'D1') -> ('salida', 'D1') (capacidad 6)
('salida', 'D1') -> C1 (capacidad 7)
C1 -> T (capacidad 8)

Camino
S -> P1 -> ('entrada', 'D1') -> ('salida', 'D1') -> C1 -> T (Flujo = 6)

Como el cuello de botella es el depósito D1 con capacidad 6, el flujo máximo es 6 y se pueden distribuir hasta 6 unidades diarias. Para cortar todo traslado, se puede cortar la arista ('entrada', 'D1') -> ('salida', 'D1'), lo que nos da un corte mínimo de tamaño 1.

"""

"""
BUSQUEDA EXHAUSTIVA

Explicacion: la estrategia consiste en aplicar reestricciones y un record, para que si se supera ese record o se incumple con alguna restriccion, volvemos para atras y probamos otra alternativa.

ESTRUCTURA DEL ARBOL DE ESTADOS

- NODOS: es el jugador actual

- RAMAS: son los equipos posibles a los que puedo agregar al jugador actual

- HOJAS: se agregaron todos los jugadores a todos los equipos posibles

- PODA: tenemos dos tipos de poda posibles:
    - PODA POR VALIDEZ: si el equipo esta completo
    - PODA POR COTA: como se busca minimizar, si la diferencia de promedios actual es mayor igual que nuestro record

PSEUDOCODIGO
"""

RECORD = float('inf')
MEJOR_ASIGNACION = []

def branch_and_bound(jugador_actual, jugadores, equipos, p):

    global RECORD, MEJOR_ASIGNACION

    n = len(jugadores)

    if jugador_actual == n:
        promedios = []
        
        for equipo in equipos:
            promedios.append(sum(equipo) / len(equipo))

        diferencia = max(promedios) - min(promedios)
        if diferencia < RECORD:
            RECORD = diferencia
            MEJOR_ASIGNACION = []

            for equipo in equipos:
                MEJOR_ASIGNACION.append(equipo.copy())
        return

    promedio_equipos = []
    for equipo in equipos:
        if len(equipo) == p:
            promedio_equipos.append(sum(equipo) / len(equipo))

    if len(promedio_equipos) >= 2:
        if max(promedio_equipos) - min(promedio_equipos) >= RECORD:
            return

    elo_actual = jugadores[jugador_actual]
    for equipo in equipos:
        if len(equipo) < p:
            equipo.append(elo_actual)
            branch_and_bound(jugador_actual + 1, jugadores, equipos, p)
            equipo.pop()

"""
ANALISIS DE COMPLEJIDAD
- Temporal: en el peor de los casos, la cota no poda ninguna rama, es decir que podemos agregar N jugadores a E equipos. Por lo tanto O(E^N). Ademas calcular el maximo y minimo de los promedios toma O(E), por lo tanto tenemos una complejidad de O(E * E^N)

- Espacial: el call stack de la recursion toma O(N) pero ademas necesitamos almacenar los equipos, lo que toma O(E). Por lo tanto, la complejidad es O(N + E) = O(N)

EJEMPLO
- Entrada: 4 jugadores con ELO [1200, 1600, 1400, 1800], tamaño de equipo p = 2 y 2 equipos vacíos. RECORD inicial = infinito.
- Ejecución:
    - Rama 1 (Solución inicial): asignamos [1200, 1600] al Equipo 0 (promedio 1400) y [1400, 1800] al Equipo 1 (promedio 1600). Llegamos a la hoja con diferencia 1600 - 1400 = 200. Actualizamos RECORD = 200 y guardamos la asignación.
    - Rama 2 (Nueva mejor solución): asignamos [1200, 1800] al Equipo 0 (promedio 1500) y [1600, 1400] al Equipo 1 (promedio 1500). Llegamos a la hoja con diferencia 1500 - 1500 = 0. Actualizamos RECORD = 0 y guardamos la nueva asignación.
    - Rama 3 (Poda por validez o cota): si un equipo ya tiene p = 2 jugadores, no se le agregan más (validez); y si ya hay al menos 2 equipos completos cuya diferencia es mayor o igual a RECORD, se poda la rama.
- Resultado: finaliza la exploración y retorna la asignación con diferencia mínima de 0 (ambos equipos con promedio 1500).
"""

"""
CLASES DE COMPLEJIDAD

EXPLICACIÓN: para probar que el problema es NP-Completo, tenemos que demostrar dos cosas:

1) Pertenece a NP: dado un certificado (un subconjunto de proyectos), podemos verificar en tiempo polinomial que su longitud es al menos k, no hay incompatibilidades entre pares de proyectos, el costo total es menor o igual a C y la ganancia total es mayor o igual a B.

2) Pertenece a NP-Hard: reducimos desde Conjunto Independiente (IS). Para eso, armamos una instancia con el mismo grafo (G' = G), donde cada proyecto corresponde a un nodo y cada arista representa una incompatibilidad entre proyectos. 

PSEUDOCÓDIGO
"""

def conjunto_independiente(grafo, k):

    proyectos = []
    incompatibilidades = []

    for nodo in grafo.nodos:
        proyectos.append((nodo, 1, 0))

    for origen, destino in grafo.aristas:
        incompatibilidades.append((origen, destino))

    B = k
    C = 0

    return caja_negra(proyectos, incompatibilidades, B, C, k)

"""
ANÁLISIS DE COMPLEJIDAD
- Temporal: copiar los nodos toma O(V) y copiar las aristas toma O(E), por lo tanto la complejidad es O(V + E), lo cual es polinomial. Ademas como solo hay una llamada a la caja negra, la reduccion es polinomial y por ultimo como IS pertenece a NP-Completo, queda demostrado formalmente que el problema es NP-Completo.

- Espacial: O(V + E) para construir y almacenar los proyectos y las incompatibilidades.

EJEMPLO
- Entrada Original: grafo G con 3 nodos (A, B, C), 2 aristas (A, B) y (B, C), y buscamos un IS de tamaño K = 2
- Reducción: creamos proyectos para A, B y C (beneficio 1 y costo 0), incompatibilidades (A, B) y (B, C), con B = 2 y C = 0
- Llamada: caja_negra(proyectos, incompatibilidades, 2, 0, 2)
- Resultado: si la caja negra devuelve True (por ejemplo, eligiendo los proyectos A y C, compatibles entre sí), significa que el grafo original G tiene un Conjunto Independiente de tamaño K = 2 ({A, C})
"""
