class Solution:
    def isPalindrome(self, s: str) -> bool:
        palabra = s.lower()
        mi_lista = []
        for letra in palabra :
            if letra.isalnum():
                mi_lista.append(letra)

        palabra_limpia =  "".join(mi_lista)
        reverso =  palabra_limpia[::-1]
        if reverso == palabra_limpia:
            return True
        else:
            return False

# cogemos la palabra y la ponemos en minusculas, luego creamos una lista vacía y recorremos cada letra de la palabra. Si el caracter es un alfanumerico la añadimos a lista
# realmente noe s una palabra, sería una frase, pero lo he llamdo así. La palabra limpia sería hacer un join de la lista sin ninguna separacion. Luego hacemos reverso al string
# y por ultimo comprobamos si el reverso es igual a la alabra limpia.
