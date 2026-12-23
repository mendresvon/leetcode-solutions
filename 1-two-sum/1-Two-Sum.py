class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {} # num: idx

        for idx, val in enumerate(nums):
            diff = target - val
            if diff in seen:
                return [idx, seen[diff]]
            seen[val] = idx