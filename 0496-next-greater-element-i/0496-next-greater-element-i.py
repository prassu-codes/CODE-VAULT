class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:  
        a=[]
        b={}
        for i in range(len(nums2)-1,-1,-1): 
            c=nums2[i]
            while a and a[-1] <= c:
                a.pop() 
            if not a: 
                b[c]=-1
            else:
                b[c]=a[-1]
            a.append(c)
        result=[]
        for j in range(len(nums1)):
            result.append(b[nums1[j]])
        return result


            



        
        