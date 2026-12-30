class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        from collections import Counter
        freq=Counter(arr)
        count=0
        for s in freq:
            if freq[s]==1:
                count+=1
            if count==k:
                return s
        return ""
        
        