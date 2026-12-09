class Solution:
    def minIncrements(self, n: int, cost: List[int]) -> int:
        correction=0
        def dfs(node):
            nonlocal correction
            if node>=len(cost):
                return 0
            lcost=dfs(2*(node+1)-1)
            rcost=dfs(2*(node+1))
            correction+=abs(rcost-lcost)
            return max(lcost,rcost)+cost[node]
        dfs(0)
        return correction
            