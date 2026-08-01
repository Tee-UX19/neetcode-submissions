class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        filtered= set(nums)

        if len(filtered)== len(nums):
            return False

        return True
        