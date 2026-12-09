class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dic={}
        for i,num in enumerate(nums):
            diff=target-num
            if diff  in dic.keys():
                return [dic[diff],i]
            dic.update({num:i})
        return [-1,-1]