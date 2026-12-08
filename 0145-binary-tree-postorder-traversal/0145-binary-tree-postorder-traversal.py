# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def postorderTraversal(self, root: TreeNode | None) -> list[int]:
        result=[] 
        stack=[] 
        if root is None:
            return result 
        stack.append(root)
        while stack:
            curr=stack.pop()
            result.append(curr.val)
            if curr.left is not None: 
                stack.append(curr.left)
            if curr.right is not None:
                stack.append(curr.right)
        return result[::-1]
                



        