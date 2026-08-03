class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        output =  []
        tdict={}
        if(len(strs)==0):
            return [[""]]
        for index,word in enumerate(strs):
            tdict[index]="".join(sorted(word))
        print(tdict)
        group={}
        for key,value in tdict.items():
            if value not in group:
                group[value] = []
            group[value].append(key)
        for key,value in group.items():
            out=[]
            for x in value:
                out.append(strs[x])
            output.append(out)
        
        return output
        