class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen_values = {}

        for i, n in enumerate(nums):
            diff = target - n
            if diff in seen_values:
                return [seen_values[diff], i]
            seen_values[n] = i
        return
        