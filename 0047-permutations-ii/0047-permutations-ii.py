class Solution:
    def permuteUnique(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        res=[]
        path=[]
        visited=[False]*len(nums)
        def back():
            if len(path)==len(nums):
                res.append(path.copy())
                return 
            for i in range(len(nums)):
                if visited[i]:
                    continue
                if i>0 and nums[i]==nums[i-1] and not visited[i-1]:
                    continue
                path.append(nums[i])
                visited[i]=True
                back()
                path.pop()
                visited[i]=False
        back()
        return res
        