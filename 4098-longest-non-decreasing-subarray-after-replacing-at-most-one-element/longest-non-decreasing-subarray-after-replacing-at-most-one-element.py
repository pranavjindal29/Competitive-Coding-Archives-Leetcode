class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        ans, pre = 1, 0
        l = 0
        while l < n:
            r = l
            while r + 1 < n and nums[r] <= nums[r + 1]:
                r += 1
            length = r - l + 1
            ans = max(ans, min(n, length + 1))
            if l > 0 and (
                pre == 1
                or length == 1
                or nums[l - 2] <= nums[l]
                or nums[l - 1] <= nums[l + 1]
            ):
                ans = max(ans, pre + length)
            pre = length
            l = r + 1
        return ans