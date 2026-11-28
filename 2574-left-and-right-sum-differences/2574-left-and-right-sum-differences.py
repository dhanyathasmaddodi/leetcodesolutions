class Solution(object):
    def leftRightDifference(self, nums):
        total = sum(nums)
        leftSum = 0
        answer = []
        for num in nums:
            rightSum = total - leftSum - num
            answer.append(abs(leftSum - rightSum))
            leftSum+=num
        return answer
              
       
        