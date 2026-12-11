from collections import deque
class Solution:
    def timeRequiredToBuy(self, tickets: list[int], k: int) -> int:
        q=deque(range(len(tickets)))
        
        t=0
        while tickets[k]>0:
            tickets[q[0]]-=1
            x=q.popleft()
            t+=1
            if tickets[x]>0:
                q.append(x)
        return t
            





        