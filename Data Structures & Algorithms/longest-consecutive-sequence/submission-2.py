class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        n = set(nums)
        best = 0
        for num in n:
            if num - 1 not in n:
                curr = num + 1
                while curr in n:
                    curr += 1
                best = max(best, curr - num)
        return best