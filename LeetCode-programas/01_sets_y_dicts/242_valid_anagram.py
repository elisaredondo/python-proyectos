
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
