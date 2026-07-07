class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        rem = {}

        for i,val in enumerate(nums):
            rev = target - val
            if rev in rem:
                return [rem[rev],i]
            rem[val] = i
        return[-1,-1]

        