
class Solution:
    def isSubtree(self, root, subRoot):

        def isSameTree(node1, node2):
            if not node1 and not node2:
                return True

            if not node1 or not node2:
                return False

            if node1.val != node2.val:
                return False

            return (
                isSameTree(node1.left, node2.left)
                and isSameTree(node1.right, node2.right)
            )

        if not subRoot:
            return True

        if not root:
            return False

        return (
            isSameTree(root, subRoot)
            or self.isSubtree(root.left, subRoot)
            or self.isSubtree(root.right, subRoot)
        )
