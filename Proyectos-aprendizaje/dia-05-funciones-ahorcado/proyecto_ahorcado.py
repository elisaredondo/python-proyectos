from random import choice

#Inicio del codigo
print('¡Bienvenido al juego del Ahorcado')
print('¡Voy a elegir una palabra!')
lista_palabras = ['gato','falta','oveja','pastel','serpiente','dromedario']
palabra_elegida = choice(lista_palabras)
print(palabra_elegida)

#funcion que cuenta letras
def contar_letras(palabra):
    numero_letras = len(palabra)
    lista_huecos = []
    for letra in range(1, numero_letras + 1):
        lista_huecos.append('_')
    ahorcado_panel = ''.join(lista_huecos)
    print(f"La palabra tiene estos huecos: {ahorcado_panel}")
    return lista_huecos

huecos = contar_letras(palabra_elegida)

print('Tienes en total 6 intentos')
intento = 6
while intento > 0:
    letra_elegida = str(input("Ingrese una letra: "))
    if len(letra_elegida) != 1:
        print('Introduce una letra')
    elif letra_elegida in palabra_elegida:
        for i in range(len(palabra_elegida)):
            if palabra_elegida[i] == letra_elegida:
                huecos[i] = letra_elegida
        print(''.join(huecos))
        if '_' not in huecos:
            print('¡Has ganado!')
            break
    elif letra_elegida not in palabra_elegida:
        print('¡No está en la palabra!')
        intento = intento - 1
else:
    print('No hay intentos')