class Solution(object):
    def myAtoi(self, s):
        """
        :type s: str
        :rtype: int
        """
        n = len(s)
        i=0
        while i < n and s[i] == " ":
            i+=1

        if i == n:
            return 0

        sign = 1
        if s[i] == "-":
            sign = -1
            i+=1
        elif s[i] == "+":
            i+=1
        
        INT_MAX = (2**31) -1
        INT_MIN = -(2**31)
        res=0
        while i<n and "0"<=s[i]<="9":
            digit = ord(s[i])- ord("0")
            res = res*10+digit

            if sign*res <= INT_MIN:
                return INT_MIN
            elif sign*res >= INT_MAX:
                return INT_MAX

            i+=1
        
        return sign*res


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna