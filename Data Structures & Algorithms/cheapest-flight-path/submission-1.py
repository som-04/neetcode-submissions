class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dest: int, k: int) -> int:
        # flights[i] = [src, dest, price]
        # use bellman-ford algorithm
       
        prices = [float('INF')]*n
        prices[src] = 0 
        
        for i in range(k+1):
            tmp_prices = prices.copy()
            
            for sc, dst, price in flights:
                if prices[sc] == float('INF'):
                    continue
                if prices[sc] + price < tmp_prices[dst]:
                    tmp_prices[dst] = prices[sc] + price
            prices = tmp_prices
                    
        if prices[dest] == float('INF'):
            return -1

        return prices[dest]
                
                
            

