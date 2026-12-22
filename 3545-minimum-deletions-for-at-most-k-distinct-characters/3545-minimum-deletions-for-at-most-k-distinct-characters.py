class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        from collections import Counter
        freq=Counter(s)
        c=len(freq)
        count=0
        unique=set(s)
        l=[]
        for ch in unique:
            l.append(freq[ch])
        l.sort()
        i=0

        while k<c:
            count+=l[i]
            i+=1
            c-=1
        return count
        