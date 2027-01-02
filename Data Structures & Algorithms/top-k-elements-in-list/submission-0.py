class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        # nums is the array
        # k is the input

        memory={}
        final_list=[]

        for i in range(len(nums)):
            memory[nums[i]]=memory.get(nums[i],0)+1

        #print(memory) #TP1

        # Sorting the memory 
        sorted_list=sorted(memory,key=memory.get,reverse=True)

        while k>0:
            final_list.append(sorted_list[k-1])
            k=k-1

        return final_list


        