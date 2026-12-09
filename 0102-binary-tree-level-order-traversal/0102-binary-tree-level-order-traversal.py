# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]: 
        if root is None:
            return []
        stack1=[root]
        stack2=[]
        res=[] 
        while stack1:
            level=[]
            while stack1:
                curr=stack1.pop(0)
                level.append(curr.val)
                if curr.left is not None:
                    stack2.append(curr.left)
                if curr.right is not None:
                    stack2.append(curr.right)
            res.append(level)
            stack1=stack2 
            stack2=[]
        return res
        
            
        