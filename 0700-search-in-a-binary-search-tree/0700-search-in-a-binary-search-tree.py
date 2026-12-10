class Solution:
    def searchBST(self, root: TreeNode | None, val: int) -> TreeNode | None:
        curr=root
        while curr:
            if curr.val==val:
                return curr
            elif val<curr.val:
                curr=curr.left
            else:
                curr=curr.right
        return None
