class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        #leetcode and GPT given approach.I did with brute force
        state=[False]*101
        for bulb in bulbs:
            state[bulb]=not state[bulb]
        res=[]
        for i in range(1,101):
            if state[i]:
                res.append(i)
        return res