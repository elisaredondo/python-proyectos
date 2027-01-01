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
    
    
