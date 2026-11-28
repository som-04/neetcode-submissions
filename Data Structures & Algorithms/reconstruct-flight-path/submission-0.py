class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        # make adj list using hashmap
        adj = {u: [] for u, v in tickets}
        tickets.sort()
        for u, v in tickets:
            adj[u].append(v)

        res = ['JFK']
        def dfs(u):
            if len(res) == len(tickets) + 1: return True
            if u not in adj: # node has no outgoing edges
                return False
            temp = list(adj[u])
            for i, v in enumerate(temp):
                adj[u].pop(i)
                res.append(v)

                if dfs(v): return True
                adj[u].insert(i,v)
                res.pop() 
            return False
        dfs("JFK")
        return res
