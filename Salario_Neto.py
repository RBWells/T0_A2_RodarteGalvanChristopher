'''
Created on 26 ago 2026

@author: NRG_SuperWells
'''
print("\nCalcular salario neto")
HorasTrabajadas=float(input("Dime las horas que trabajaste: "))
precioHora=float(input("Dime cuanto te pagan por hora: "))
horasExtra=float(input("Dime las horas extra trabajadas: "))
IVA=float(input("Dime el costo del IVA: "))
impuestos=float(input("Dime cuanto te cobran de impuesto: "))

HorasExt=horasExtra*(precioHora*2) 
salarioBruto=HorasTrabajadas * precioHora + HorasExt
salarioNeto=salarioBruto-IVA-impuestos

print(f"Tu salario es de: {salarioNeto}")