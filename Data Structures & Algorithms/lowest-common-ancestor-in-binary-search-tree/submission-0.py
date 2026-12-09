# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        current = root
        if p.val < q.val: p, q = q, p
        while current is not None:
            if current.val == p.val:
                return p # Otherwise no descendant
            elif current.val == q.val:
                return q

            # Case included, ez: it's current
            if p.val > current.val > q.val:
                return current
            elif current.val > p.val:
                # current is larger that q and p: both on the left.
                # advance left
                current = current.left
            elif q.val > current.val:
                # Both right
                current = current.right