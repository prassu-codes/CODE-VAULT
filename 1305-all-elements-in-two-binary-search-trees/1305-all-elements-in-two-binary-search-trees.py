class Solution:
    def getAllElements(self, root1, root2):
        def getElements(node,e):
            if not node:
                return
            getElements(node.left,e)
            e.append(node.val)
            getElements(node.right,e)
        e1=[]
        e2=[]
        getElements(root1,e1)
        getElements(root2,e2)
        return sorted(e1+e2)
