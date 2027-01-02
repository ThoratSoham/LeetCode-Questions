class Solution(object):
    def hammingWeight(self, n):
        """
        :type n: int
        :rtype: int
        """
        count = 0
        code = bin(n)
        for i in code:
            if i == '1':
                count+=1
        return count