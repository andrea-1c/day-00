#promedio de 5 personas; escribe la edad de la primera persona 
a = input("Ingrese la nota 1: ")
print(f"Nota ingresada: {a}")

b = input("Ingrese la nota 2: ")
print(f"Nota ingresada: {b}")

c = input("Ingrese la nota 3: ")
print(f"Nota ingresada: {c}")

d = input("Ingrese la nota 4: ")
print(f"Nota ingresada: {d}")

e = input("Ingrese la nota 5: ")
print(f"Nota ingresada: {e}")

num_a = int (a)
num_b = int (b)
num_c = int (c)
num_d = int (d)
num_e = int (e)

sum = num_a + num_b + num_c + num_d + num_e 
promedio = sum / 5

print(f"El promedio de las cinco notas ingresadas es: {promedio}")