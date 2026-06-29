
nombre = input("Ingresa el nombre del estudiante: ")

nota1 = float(input("Ingresa la primera nota: "))
nota2 = float(input("Ingresa la segunda nota: "))
nota3 = float(input("Ingresa la tercera nota: "))

suma_notas = nota1 + nota2 + nota3

promedio = suma_notas / 3

print(f"El promedio final de {nombre} es: {promedio:.2f}")
