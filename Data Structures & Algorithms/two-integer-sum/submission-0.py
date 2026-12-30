class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        memory={}
        index_list=[]

        for i in range(len(nums)):
            diff=target-nums[i]

            if diff not in memory:
                memory[nums[i]]=i
            else:
                index_list.append(memory[diff])
                index_list.append(i)
                return index_list





        