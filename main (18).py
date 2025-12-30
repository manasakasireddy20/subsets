class Solution:
    def solve(self,nums,idx,out,l):
        if idx==len(nums):
            out.append(l[:])
            return out
        l.append(nums[idx])
        self.solve(nums,idx+1,out,l)
        l.pop()
        self.solve(nums,idx+1,out,l)

    def subsets(self, nums): 
        out=[]
        self.solve(nums,0,out,[])
        return out

           