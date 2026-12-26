class Solution(object):
    def maxDepth(self, s):
        """
        :type s: str
        :rtype: int
        """

        max_depth = 0
        depth = 0
        for ch in s:
            if ch == "(":
                depth+=1
                max_depth = max(depth, max_depth)
            elif ch == ")":
                depth-=1
        return max_depth

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna