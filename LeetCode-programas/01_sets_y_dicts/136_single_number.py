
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
