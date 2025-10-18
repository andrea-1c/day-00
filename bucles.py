for i in range(10, 20, 2):
    print(f" i vale {i} en este momento.")



nombres = ["Andre", "Irma"]

for name in nombres:
    print(f"El nombres es {name}")

indexes = ["primer", "segundo", "tercer"]
productos = []

for index in indexes:
    p = input(f"Ingrese el nombre del {index} producto: ")
    productos.append(p)

for producto in productos: 
    print(f"El usuario a comprado una {producto}")
