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

