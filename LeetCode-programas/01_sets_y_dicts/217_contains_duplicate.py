class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        vistos = set()
        numbers = []

        for n in nums1:
            vistos.add(n)  # No hace falta el if; el set ignora duplicados solo

        for i in nums2:
            if i in vistos:
                numbers.append(i)
                vistos.remove(i)

        return numbers
    
    
# tenemos dos listas de integers. Para cada uno de los numeros de la lista 1, nos añadimos , si están repes se ignoran solos. Luego, cogemos los numeros de la lista 2,
# si el número está en vistos, lo poemos en la lista numers y lo quitamos del set vistos. Retornamos numbers y tendremos los números que se encuentran en ambas listas.
