class Solution(object):
    def leftRightDifference(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]

        Compressed one-liner using prefix sums.
        Time:  O(n)
        Space: O(n)
        """
        prefix = [0] + list(__import__('itertools').accumulate(nums))
        total = prefix[-1]
        return [abs(prefix[i] - (total - prefix[i+1])) for i in range(len(nums))]
