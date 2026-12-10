class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        nums_mapping = {nums[i]: i for i in range(len(nums))}
        for num1, num2 in operations:
            nums_mapping[num2] = nums_mapping[num1]
            del nums_mapping[num1]
        
        for num, pos in nums_mapping.items():
            nums[pos] = num
        return nums