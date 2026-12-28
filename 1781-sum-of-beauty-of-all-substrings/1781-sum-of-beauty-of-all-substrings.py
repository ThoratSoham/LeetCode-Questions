class Solution(object):
    def beautySum(self, s):
        """
        :type s: str
        :rtype: int
        """
        n = len(s)
        total = 0

        for i in range(n):
            freq = {}
            for j in range(i,n):
                ch = s[j]
                freq[ch] = freq.get(ch,0)+1
                total += max(freq.values()) - min(freq.values())
        return total