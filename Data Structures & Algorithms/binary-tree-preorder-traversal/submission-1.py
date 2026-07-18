# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def preorderTraversal(self, root: Optional[TreeNode]) -> List[int]:

        res = []
        stack = []
        curr = root

        while curr or stack:
            
            if curr:
                res.append(curr.val)
                if curr.right:
                    stack.append(curr.right)
                curr = curr.left

            else:
                curr = stack.pop()

        return res


        # res = []
        # def pre_traversal(root):
        #     if not root:
        #         return
        #     res.append(root.val)
        #     pre_traversal(root.left)
        #     pre_traversal(root.right)
        
        # pre_traversal(root)
        # return res




