from collections import Counter
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # Re did again with no help
        if len(s)!=len(t):
            return False
        freq={}
        freq=Counter(s)
        for ch in t:
            if ch in freq:
                freq[ch]-=1
            else:
                return False
        for val in freq.values():
            if val!=0:
                return False
        return True


        