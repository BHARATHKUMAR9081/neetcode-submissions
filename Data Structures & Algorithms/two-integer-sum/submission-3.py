class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        li=[]
        for i in range(len(nums)):
            li.append([nums[i],i])
        li.sort()
        i,j=0,len(nums)-1
        while i<j:
            sum = li[i][0]+li[j][0]
            if sum ==target:
                return [min(li[i][1],li[j][1]),max(li[i][1],li[j][1])]
            elif sum>target:
                j-=1
            else:
                i+=1

        return[-1,-1]