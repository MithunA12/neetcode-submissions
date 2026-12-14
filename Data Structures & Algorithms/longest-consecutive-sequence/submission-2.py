class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        s = set(nums)

        best = 1

        for num in s:
            if num - 1 not in s:
                length = 1
                while num + length in s:
                    length += 1
                    best = max(best, length)
        
        return best
        