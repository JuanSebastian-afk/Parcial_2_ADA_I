#!/usr/bin/env python3

import heapq
import os


def cookies(k, A):
    # Construir el montón de mínimos.
    heapq.heapify(A)
    operaciones = 0

    # Mientras la galleta menos dulce no alcance el umbral k.
    while A and A[0] < k:
        if len(A) < 2:
            return -1

        # Extraer las dos galletas menos dulces.
        a = heapq.heappop(A)
        b = heapq.heappop(A)

        # Combinar las galletas e insertar la nueva en el montón.
        nueva = a + 2 * b
        heapq.heappush(A, nueva)
        operaciones += 1

    return operaciones


if __name__ == "__main__":
    n, k = map(int, input().split())
    A = list(map(int, input().split()))
    resultado = cookies(k, A)

    # Compatible con HackerRank y con la ejecución local.
    ruta_salida = os.environ.get("OUTPUT_PATH")
    if ruta_salida:
        with open(ruta_salida, "w") as archivo:
            archivo.write(f"{resultado}\n")
    else:
        print(resultado)
