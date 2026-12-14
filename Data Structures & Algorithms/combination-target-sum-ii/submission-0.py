class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        
        s=set()

        def dfs(i,subs,total):

            if total==target:
                s.add(tuple(subs))

            if i>=len(candidates) or total>target:
                return

            subs.append(candidates[i])
            dfs(i+1,subs,total+candidates[i])
            subs.pop()
            dfs(i+1,subs,total)

        dfs(0,[],0)
        res=list(map(list,s))

        return res


        

            




