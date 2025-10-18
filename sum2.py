#pedir 10 numeros, imprimir la suma y el promedio
lista_numeros = []

NUM_ITERACIONES = 10

for i in range(NUM_ITERACIONES):
    valor_crudo = input(f"Numero {i+1}: ")
    valor_curado = int(valor_crudo)

    lista_numeros.append(valor_curado)

suma = 0

for numero in lista_numeros:
    suma = suma + numero
    
print(f"La suma de los números es: {suma}")

promedio = suma / NUM_ITERACIONES
print(f"El promedio de los números es: {promedio}")

