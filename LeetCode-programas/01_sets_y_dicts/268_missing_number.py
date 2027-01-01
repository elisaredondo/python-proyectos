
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

