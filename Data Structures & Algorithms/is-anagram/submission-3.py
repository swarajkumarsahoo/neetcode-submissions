class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        memoryS={}
        memoryT={}
        check=0

        if(len(s)!=len(t)):
            return False

        for i in range(len(s)):
            memoryS[s[i]]=1+memoryS.get(s[i],0)
            #print("Memory S", memoryS)

        for i in range(len(t)):
            memoryT[t[i]]=1+memoryT.get(t[i],0)
            #print("Memory T", memoryT)

        for key in memoryS:
            if(memoryS[key]!=memoryT.get(key,0)):
                return False
        
        return True
        