#!/bin/python3

import math
import os
import random
import re
import sys
import heapq

#
# Complete the 'cookies' function below.
#
# The function is expected to return an INTEGER.
# The function accepts following parameters:
#  1. INTEGER k
#  2. INTEGER_ARRAY A
#

def cookies(k, A):
    # Formula a + 2(b)
    # con a: la galleta menos dulce. Y b: la segunda galleta menos dulce
    
    #contruir el min heap
    heapq.heapify(A)
    
    # inicializar el contador de operaciones
    operaciones = 0
    
    # Mientras la galleta menos dulce cumpla
    while A and A[0] < k:
        
        # Verifica si es posible continuar
        if len(A) < 2:
            return -1
       
       # Extraemos las dos galletas con las dulzuras mas bajas 
        a = heapq.heappop(A)
        b = heapq.heappop(A)
        
        # Calcular el nivel de dulzura
        nueva = a+(2*b)
        
        # Incertamos la nueva galleta en el arreglo
        heapq.heappush(A, nueva)
        
        operaciones += 1
    return operaciones
            
    
    

if __name__ == '__main__':
    
       
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    first_multiple_input = input().rstrip().split()

    n = int(first_multiple_input[0])

    k = int(first_multiple_input[1])

    A = list(map(int, input().rstrip().split()))

    result = cookies(k, A)

    fptr.write(str(result) + '\n')

    fptr.close()


# Codigo para ejecutarlo localmente
if __name__ == "__main__":
    n, k = map(int, input().split())
    A = list(map(int, input().split()))

    print(cookies(k, A))