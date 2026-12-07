class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        #Karthik helped
        count=0
        bucket=set()
        n=len(hamsters)
        for i in range(n):
            if hamsters[i]=="." or ((i-1)>=0 and (i-1) in bucket):
                continue
            elif (i+1)<n and hamsters[i+1]==".":
                bucket.add(i+1)
                count+=1
            elif (i-1)>=0 and hamsters[i-1]==".":
                count+=1
            else:
                return -1
        return count