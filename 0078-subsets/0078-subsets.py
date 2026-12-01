class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        r=[]
        def sub(a,p):
            r.append(p)
            for i in range(a,len(nums)):
                sub(i+1,p+[nums[i]])

        sub(0,[])
        return r
            
        