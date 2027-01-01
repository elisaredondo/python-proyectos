class Solution2:
    def containsDuplicate(self, nums: list[int]) -> bool:
        vistos = set()
        for n in nums:
            if n not in vistos:
                vistos.add(n)
            else:
                return True
        return False

#a la función le pasamos una lista de integers.
# para cada numero, comprobamos si no está en el set vistos, y lo añadimos.
# Si síq ue está, retornamos true, si acabsmos la lista y el set, nos retorna false (no hay ningún duplicado)
