
class Solution3:
    def missingNumber(self, nums: list[int]) -> int:
        largo= len(nums)
        numeros = set()
        for i in range(0,largo+1):
            numeros.add(i)
        
        for n in nums:
            if n in numeros:
                numeros.remove(n)
        return numeros.pop()

# a la función le pasamos una lista nums, nos va  devolver un int.
# calculamos el largo de la lista y lo guardamos en largo. Luego creamos un set vacio llamdo números.
# Hacemos un contado que va de 0 a largo+1 pues el número superior no es inclusive, el 0 no habría hecho falta pues siempre se añade.
# Añadimos por cada set, un número al set (vamos que se hace un set con (1,2,3,....)
# Para cada número en la lista, comprobamos si dicho número se encuentra en el set, si lo está lo quitamos del set.
#finalmente con pop, obtenemos el número que no está en la lista.
