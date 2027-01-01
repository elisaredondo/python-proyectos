
class Solution5:
    def isAnagram(self, s: str, t: str) -> bool:
        conteo_s = {}
        conteo_t = {}
        for letra in s:
            if letra not in conteo_s:
                conteo_s[letra] = 1
            else:
                conteo_s[letra] = conteo_s[letra]+1
        for letra in t:
            if letra not in conteo_t:
                conteo_t[letra] = 1
            else:
                conteo_t[letra] = conteo_t[letra]+1
        if conteo_s ==conteo_t :
            return True
        else:
            return False

# Tenemos dos string y la función nos devolverá un booleano. 
# Primero, para cada letra en s, si la letra no está en conteo_s (que al principio está vacío), añade una clave, que será dicha letra, con un valor 1.
# Si si que existe ya dicha clva,e lo que se hace es que se suma 1 al valor (cuantas veces hemos visto una letra).
#Hacemos lo mismo para la otra string y finalmente comporbamos si ambos diccionarios son iguales, si es así, nos retorna true, si no, false.
