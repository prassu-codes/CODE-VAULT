class Solution:
    def preorderTraversal(self, root: TreeNode | None) -> list[int]: 
        output=[]
        def walk(curr):
            if curr:
                output.append(curr.val)
                walk(curr.left)
                walk(curr.right)  
        walk(root)
        return output 