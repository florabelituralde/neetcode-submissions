class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        nums.sort()
        pointer = 0
        for i in nums:
            if i == pointer:
                return True
            pointer += 1
        return False    