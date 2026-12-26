class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        from collections import Counter
        f=Counter(bulbs)
        l=[]
        unique=sorted(set(bulbs))
        for bulb in unique:
            if f[bulb]%2==1:
                l.append(bulb)
        return l
