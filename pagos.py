#El usuario tiene un saldo en su cuenta. saldo= x
#Pedir tres compras
#sumar costos, luego validar si le alcanza o le falta el dinero.

monto_inicial = 1200
a = input("Ingrese el costo del primer producto: ")
print(f"El costo ingresado es: {a}")

b = input("Ingrese el costo del segundo producto: ")
print(f"El costo ingresado es: {b}")

c = input("Ingrese el costo del tercer producto: ")
print(f"El costo ingresado es: {c}")

p_a = int(a)
p_b = int(b)
p_c = int(c)

sum = p_a + p_b + p_c 
print(f"La suma de los productos comprados es {sum}")

if sum <= 1200:
    print("Gracias por la compra")
else:
    print("Saldo insuficiente ")