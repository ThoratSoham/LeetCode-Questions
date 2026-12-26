class Solution(object):
    def removeOuterParentheses(self, s):
        """
        :type s: str
        :rtype: str
        """
        result = []
        depth = 0
        for bracket in s:
            if  bracket == "(":
                if (depth > 0):
                    result.append('(')
                depth+=1
            else:
                depth-=1
                if (depth > 0):
                    result.append(')')
                    
        return "".join(result)             

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna