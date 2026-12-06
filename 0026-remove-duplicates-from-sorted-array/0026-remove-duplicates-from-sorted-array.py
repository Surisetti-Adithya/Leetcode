class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        nums[:len(set(nums))] = sorted(set(nums))
        return len(set(nums))
