class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for index, num in enumerate(nums):
            need = target - num
            if need in seen: return [seen.get(need), index]
            seen[num] = index
        return []