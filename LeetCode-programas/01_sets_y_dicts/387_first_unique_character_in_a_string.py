class Solution:
    def firstUniqChar(self, s: str) -> int:
        mi_diccionario = {}

        for letra in s:
            if letra not in mi_diccionario:
                mi_diccionario[letra] = 1
            else:
                mi_diccionario[letra] += 1
#creamos un diccionario en el que si la letra no está la añadimos como clave y le ponemos 1 (de cuantas veces ha salido), y si no, le añadimos un conteo.
        for i, letra in enumerate(s):
            if mi_diccionario[letra] == 1:
                return i
# para cada index de cda letra en la palabra s, con enummerate, comparamos si para dicha letra, buscándola como clave en el diccionario, tiene un 1, como va recorriendo el diccionario nos sale la primera
        return -1
