# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:

        from collections import deque
        queue = deque()
        level_order = []

        if root == None:
            return []

        queue.append(root)

        while queue:
            level = []
            level_size = len(queue)

            for i in range(level_size):
                curr = queue.popleft()

                if curr.left != None:
                    queue.append(curr.left)
                if curr.right != None:
                    queue.append(curr.right)
                
                level.append(curr.val)

            level_order.append(level)

        return level_order


        


            


       
        