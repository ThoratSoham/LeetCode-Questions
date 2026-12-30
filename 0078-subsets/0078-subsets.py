class Solution(object):
    def subsets(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        ans = [[]]

        for x in nums:
            ans += [curr + [x] for curr in ans]
        return ans