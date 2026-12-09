# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def insertIntoBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        if root is None:
            return TreeNode(val)
        def dfs(node) -> TreeNode:
            if node is None:
                return
            if node.val > val and node.left is None:
                node.left = TreeNode(val)
                return root
            elif node.val > val:
                dfs(node.left)
            elif node.val < val and node.right is None:
                node.right = TreeNode(val)
                return root
            elif node.val < val:
                dfs(node.right)
            return node
        return dfs(root)