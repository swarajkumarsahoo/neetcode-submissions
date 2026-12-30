class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        memory={}
        c=0
        for i in range(len(nums)):
            if nums[i] not in memory:
                memory[nums[i]]=1
            else:
                memory[nums[i]]=memory[nums[i]]+1
        
        #print(memory)
        
        for key in memory:
            #print(key)
            if memory[key]>1:
                c=c+1
        
        if c==0:
            return False
        else:
            return True
        