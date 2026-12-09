class Solution:
    def maxStrength(self, nums: List[int]) -> int:
        nums.sort()
        positive = [i for i in nums if i > 0]
        negative = [i for i in nums if i < 0]
        negative_num = negative if len(negative)%2==0 else negative[:len(negative)-1]
        ans = 1
        if not positive and not negative_num:
            return max(nums)
      
        for i in positive + negative_num:
            ans*=i
        return ans