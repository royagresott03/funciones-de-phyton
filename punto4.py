def es_par(numero):
    if numero % 2 == 0:
        return True
    else:
        return False


# Probar la función
num = int(input("Digite un número: "))

print(es_par(num))
