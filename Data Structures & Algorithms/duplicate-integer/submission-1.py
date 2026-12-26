class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        accumulator = []
        output = False
        for num in nums:
            if num not in accumulator:
                accumulator.append(num)
            else:
                output = True
        return output
