class Solution:
    def addDigits(self, num: int) -> int:
        count=0
        temp=num
        while temp>0:
            count+=(temp%10)
            temp=temp//10
        if count>=10:
            return self.addDigits(count)
        else:
            return count

