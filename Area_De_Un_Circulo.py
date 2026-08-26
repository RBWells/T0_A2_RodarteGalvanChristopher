'''
Created on 26 ago 2026

@author: NRG_SuperWells
'''
import math

from Area_De_Un_Triangulo import area
from cmath import pi
print("\nObtencion del area de un circulo")
radio=float(input("Dime el radio del circulo: "))

area=((math.pi)*math.pow(radio, 2)) 

print(f"El area del circulo es de: {area}")