class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        memory={}
        l=[]
        for word in strs:
            sorted_word="".join(sorted(word))
            #print(sorted_word)
            if sorted_word not in memory:
                memory[sorted_word]=list([word])
            else:
                memory[sorted_word].append(word)
        #print(memory)

        final_list=[]
        for key in memory:
            final_list.append(memory[key])

        return final_list
        