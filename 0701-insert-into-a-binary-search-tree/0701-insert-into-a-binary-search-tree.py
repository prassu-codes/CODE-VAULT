class Solution:
    def insertIntoBST(self, root: TreeNode | None, val: int) -> TreeNode | None:
        new=TreeNode(val)
        if root is None:
            return new
        curr=root
        while True:
            if val<curr.val:
                if curr.left is None:
                    curr.left=new
                    break
                curr=curr.left
            else:
                if curr.right is None:
                    curr.right=new
                    break
                curr=curr.right
        return root
