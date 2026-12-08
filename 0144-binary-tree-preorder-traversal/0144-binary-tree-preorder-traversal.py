class Solution:
    def preorderTraversal(self, root: TreeNode | None) -> list[int]: 
        a=[]
        stack=[]
        if root is None:
            return a
        stack.append(root)
        while stack:
            curr=stack.pop()
            a.append(curr.val) 
            if curr.right is not None:
                stack.append(curr.right)
            if curr.left is not None:
                stack.append(curr.left)
        return a
            