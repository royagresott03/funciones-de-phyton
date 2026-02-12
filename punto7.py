def cuadrado_y_cubo(n):
    cuadrado = n ** 2
    cubo = n ** 3
    return cuadrado, cubo
num = int(input("Digite un número: "))
c, cu = cuadrado_y_cubo(num)

print("Cuadrado:", c)
print("Cubo:", cu)