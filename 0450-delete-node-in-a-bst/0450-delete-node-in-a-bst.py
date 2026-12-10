class Solution:
    def deleteNode(self, root, key):
        if root is None:
            return None
        if key<root.val:
            root.left=self.deleteNode(root.left,key)
        elif key> root.val:
            root.right=self.deleteNode(root.right,key)
        else:
            if root.left is None:
                return root.right
            if root.right is None:
                return root.left
            #two children with predecessor (do dry run to understand)
            curr=root.left
            while curr.right:
                curr=curr.right
            root.val=curr.val
            root.left=self.deleteNode(root.left,curr.val)
        return root

        