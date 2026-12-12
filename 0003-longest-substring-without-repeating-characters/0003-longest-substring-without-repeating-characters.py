class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        #Practiced again with no help
        res=0
        l=0
        seen=set()
        for r in range(len(s)):
            while s[r] in seen:
                seen.remove(s[l])
                l+=1
            seen.add(s[r])
            res=max(res,r-l+1)
        return res
