# Programa para calcular el salario neto

salario_bruto =  float(input("Ingresa el salario bruto: "))
porcentaje_impuestos = float(input("Ingresa el porcentaje de impuestos (ej. 16) "))
deducciones = float(input("Ingresa el monto de deducciones adicionales: "))

monto_impuestos = salario_bruto * (porcentaje_impuestos / 100)
salario_neto = salario_bruto - monto_impuestos - deducciones 

print(f"El salario neto a recibir es: ${salario_neto:.2f}")
