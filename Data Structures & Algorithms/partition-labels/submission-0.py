class Solution:
    def partitionLabels(self, s: str) -> List[int]:

        
        count={}
        for i in s:
            count[i]=count.get(i,0)+1
        
        sub_count=0
        res=[]
        occured=[]
        for i in range(len(s)):
            count[s[i]]-=1
            occured.append(s[i])
            sub_count+=1
            if count[s[i]]==0:
                flag=1
                for i in occured:
                    if count[i]!=0:
                        flag=0
                        break
                if flag:
                    res.append(sub_count)
                    sub_count=0
                    occured=[]


        

        return res
            



        

        