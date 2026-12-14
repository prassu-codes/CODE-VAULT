class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        ans=[]
        def solve(i,path):
            if i==len(nums):
                ans.append(path.copy())
                return

            path.append(nums[i])
            solve(i+1,path)

            path.pop()
            solve(i+1,path)
            
        solve(0,[])
        return ans        