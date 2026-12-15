class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        res=[]
        path=[]
        used=[False]*len(nums)
        def back():
            if len(path)==len(nums):
                res.append(path.copy())
                return 
            for i in range(len(nums)):
                if used[i]:
                    continue
                path.append(nums[i])
                used[i]=True
                back()
                path.pop()
                used[i]=False
        back()
        return res
            

        