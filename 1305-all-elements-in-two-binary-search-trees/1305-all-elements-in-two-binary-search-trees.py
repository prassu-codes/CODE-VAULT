
class Solution:
    def getAllElements(self, root1, root2):
        def inorder(root, arr):
            if root is None:
                return
            inorder(root.left,arr)
            arr.append(root.val)
            inorder(root.right,arr)
        a,b=[],[]
        inorder(root1,a)
        inorder(root2,b)
        i=0
        j=0
        res=[]
        while i<len(a) and j<len(b):
            if a[i]<b[j]:
                res.append(a[i])
                i+=1
            else:
                res.append(b[j])
                j+=1
        while i<len(a):
            res.append(a[i])
            i+=1
        while j<len(b):
            res.append(b[j])
            j+=1
        return res
