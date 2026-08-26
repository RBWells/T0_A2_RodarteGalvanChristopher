'''
Created on 26 ago 2026

@author: NRG_SuperWells
'''
import math
print("\nSolucion de la ecuacion Cuadratica")
a=float(input("Dime el valor de a: "))
b=float(input("Dime el valor de b: "))
c=float(input("Dime el valor de c: "))

raiz = abs(math.pow(b,2) - 4*a*c)
raizPrime=math.sqrt(raiz)
operacionP=(-(b) + raizPrime)/2*a
operacionN=(-(b) - raizPrime)/2*a

print(f"El resultado de la ecuacion positiva es: {operacionP}")
print(f"El resultado de la ecuacion Negativa es: {operacionN}")