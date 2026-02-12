def agregar_numero(lista, numero):
    lista.append(numero)
    return lista
mi_lista = [1, 2, 3]

nuevo = int(input("digite un número para agregarlo a la lista: "))

resultado = agregar_numero(mi_lista, nuevo)

print("este es el resultado de la lista:", resultado)
