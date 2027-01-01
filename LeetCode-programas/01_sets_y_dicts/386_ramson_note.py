
class Solution5:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        contenedor_1 = {}
        contenedor_2 = {}
        for letra in ransomNote:
            if letra not in contenedor_1:
                contenedor_1[letra] = 1
            else:
                contenedor_1[letra] += 1

        for letra in magazine:
            if letra not in contenedor_2:
                contenedor_2[letra] = 1
            else:
                contenedor_2[letra] += 1

        for clave, valor in contenedor_1.items():
            if clave not in contenedor_2 or contenedor_2[clave] < valor:
                return False

        return True

# tenemos dos stringws. Creamos dos diccionarios. Para cada ltra en el string 1, comprobamos si no está en el contenedor 1, si no está , añadimos una clave con dicha letra y un value 1.
# Si sí que está, sumamos 1 al value. Hacemos lo mismo con el otro string. 
#Sacamos los items del diccionario, para obtener clave y valor, y comprobamos si la clave no está en contenedor 2, o el valor de dicha clave es menor, nos retorna falso, porque no 
#podremos crear la palabra con las letras de la otra. Si todo va bien, simpelmente retorna True.
