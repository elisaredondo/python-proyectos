class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        vistos = {}  

        for i, numero in enumerate(nums):
            diferencia = target - numero
            if diferencia in vistos:
                return [vistos[diferencia], i]
            vistos[numero] = i
#para cada index y numero de mi lissta, con enumerate, vemos cuanto es la diferencia entre target y numero.
#si la diferencia está en vistos, retornamos una lista donde pone el valor , que es el index, de diferencia en el diccionario vistos, y el index de numero
#si no esta, ponemos en el diccionario el numero como clave y su valor como el index.
#de esta forma, si por ejemplo buscamos target 9, y tenemos [2,7,3], hariamos 9-7 = 2 ¿Está en el diccionario? NO. vistos= {'2' : 0}.
#luego hacemos 9-7=2, ¿Está 2 en vistos? Sí, pues entonces ponemos [valor de 2 en vistos, index de 7 en nums]
