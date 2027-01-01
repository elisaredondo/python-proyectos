class Solution2:
    def containsDuplicate(self, nums: list[int]) -> bool:
        vistos = set()
        for n in nums:
            if n not in vistos:
                vistos.add(n)
            else:
                return True
        return False
