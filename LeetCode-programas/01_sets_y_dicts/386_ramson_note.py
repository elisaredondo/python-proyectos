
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
