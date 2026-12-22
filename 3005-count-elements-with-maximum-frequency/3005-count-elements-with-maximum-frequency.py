class Solution:
    def maxFrequencyElements(self, nums: List[int]) -> int:
        from collections import Counter
        freq=Counter(nums)
        count=0
        max_count=max(freq.values())
        for val in freq.values():
            if val==max_count:
                count+=val
        return count