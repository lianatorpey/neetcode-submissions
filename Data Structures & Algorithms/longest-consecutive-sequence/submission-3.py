class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        n = set(nums) # remove duplicates
        best = 0 # longest consecutive sequence so far
        for num in n: # iterate over the unique numbers
            # if num - 1 IN n, then not the beginning, wait for the start
            if num - 1 not in n: # start counting at the beginning of a streak
                curr = num + 1 # next consecutive number
                while curr in n: # as long as the current consecutive number is in there
                    curr += 1 # keep looking for the next one
                best = max(best, curr - num) # diff. between how far we got from where start
        return best