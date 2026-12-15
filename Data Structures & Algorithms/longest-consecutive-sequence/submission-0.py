class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = set(nums)
        starts = {n for n in nums if n-1 not in nums}

        maxcnt = 0
        for s in starts:
            cnt = 1
            while s+1 in nums:
                cnt += 1
                s += 1
            if cnt > maxcnt:
                maxcnt = cnt
        return maxcnt