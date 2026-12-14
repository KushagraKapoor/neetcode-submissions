class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        memory={}
        def dp(amount):
            if amount==0:
                return 0
            if amount in memory:
                return memory[amount]
            
            res=1e9
            for coin in coins:
                if amount-coin>=0:
                    res=min(res,1+dp(amount-coin))
                
            memory[amount]=res

            return res
        

        minCoins=dp(amount)

        return -1 if minCoins >= 1e9 else minCoins