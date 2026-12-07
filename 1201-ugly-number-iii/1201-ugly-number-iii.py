class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        from math import lcm
        #Motham gpt helped
        def count(x):
            return (x//a+x//b+x//c
            -x//lcm(a,b)
            -x//lcm(b,c)
            -x//lcm(c,a)
            +x//lcm(a,b,c))
        low=1
        high=min(a,b,c)*n
        while low<high:
            mid=(low+high)//2
            if count(mid)>=n:
                high=mid
            else:
                low=mid+1
        return low
