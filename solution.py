class Solution(object):
    def leftRightDifference(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        # Initially, the right sum is the total sum of all elements
        right_sum = sum(nums)
        left_sum = 0
        answer = []

        for num in nums:
            # Current element is no longer to the right of itself
            right_sum -= num

            # Calculate the absolute difference and add to answer
            answer.append(abs(left_sum - right_sum))

            # Current element moves to the left side for the next iteration
            left_sum += num

        return answer
