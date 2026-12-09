from collections import deque
class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        if root is None:
            return 0
        queue=deque([root])
        depth=0
        while queue:
            for i in range(len(queue)):
                curr=queue.popleft()
                if curr.left is not None:
                    queue.append(curr.left)
                if curr.right is not None:
                    queue.append(curr.right)
            depth+=1 
        return depth