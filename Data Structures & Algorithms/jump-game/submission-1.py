import heapq

class Solution:

    def canJump(self, nums: List[int]) -> bool:
        if len(nums) == 1: return True
        explored = set()
        explore = [0]
        heapq.heapify(explore)
        while len(explore) > 0:
            node = -heapq.heappop(explore)
            if node not in explored:
                explored.add(node)
                for reachable_node in range(min(len(nums) - 1, node + nums[node]), node, -1):
                    if reachable_node not in explored:
                        if reachable_node == len(nums) - 1:
                            return True
                        heapq.heappush(explore, -reachable_node)
        return False
