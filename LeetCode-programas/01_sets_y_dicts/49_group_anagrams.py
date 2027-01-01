class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        
        mi_diccionario = {}

        for palabra in strs:
            clave = "".join(sorted(palabra))
        
            if clave not in mi_diccionario:
                 mi_diccionario[clave] = [palabra]
            else:
                mi_diccionario[clave].append(palabra)
        return list(mi_diccionario.values())


# Para cada palabra en la lista strs, creamos la clave , como usamos sortes nos devuelve una lista y debemos volver a hacerle join sin ningun separador
# luego comprobamos si clave NO ESTÁ en el diccionario, si es así, añadimos al diccionario una entrada con la clave [clvave] y el value una lista, que por eso se pone {palabra]
# si sí que está , simplemente para esa clave añadimos otra palabra a la lista.
#Finalmente listamos las values del diccionario (y nos saldrán en la misma lista las palabras que sean anagramas)
