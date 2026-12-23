class Solution(object):
    def subarraySum(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        s = {0:1}
        preSum = 0
        count = 0
        for num in nums:
            preSum += num
            count += s.get(preSum - k, 0)
            s[preSum] = s.get(preSum, 0)+1
        return count

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna