
class Solution4:
    def singleNumber(self, nums: list[int]) -> int:
        not_repeated = set()
        repeated = set()

        for n in nums:
            if n not in not_repeated:
                not_repeated.add(n)
            else:
                repeated.add(n)

        for n in nums:
            if n not in repeated:
                return n

#para cada numero en la lista nums, si no está en el set not_repeated, lo añadimos, si sí que está lo añadimos a repeated. Luego volvemos a hacer otro bucle for en el que si
# el numero no está en repeated, nos lo devuelve, esto es para listas en las que se repiten números [2,2,3,4,4] y queremos que nos devuelva los núemros que NO se repiten.
# En ese ejemplo, cogería el 2 y si no está en not repeated lo añade (lo cual está). Luego se encuentra otro 2, y como sí está, lo añade a repeated. Añade a no repeated al 3
# y con los 4 hace lo mismo que con los doses. Finalmente, el único numero n de la lista que no está en repeated es el 3. Probablemente haya una forma mejor.
