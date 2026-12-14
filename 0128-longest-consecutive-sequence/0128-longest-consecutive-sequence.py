class Solution(object):
    def longestConsecutive(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        num_set = set(nums)
        best = 0

        for x in num_set:
            if (x-1) not in num_set:
                curr = x
                len = 1

                while (curr+1) in num_set:
                    curr+=1
                    len+=1

                if best < len:
                    best = len
        return best

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna