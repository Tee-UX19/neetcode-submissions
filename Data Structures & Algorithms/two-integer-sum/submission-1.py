class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        output=[]
        my_dict = {}
        for index , num in enumerate(nums):
            diff= target - num
            if(diff in my_dict):
                index_of_diff=my_dict[diff]
                output=[index_of_diff,index]
                break
            else:
                my_dict[num]=index


        return output
            


        