class Solution:
    def findDuplicates(self, nums: list[int]) -> list[int]:
        d=[]
        e=set()
        for i in nums:
            if i in e:
                d.append(i)
            else:
                e.add(i)
        return d