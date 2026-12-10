class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        temp=temperatures
        w=len(temp)
        a=[0]*len(temp)
        n=[]
        c=0
        for i in range(w):
            while n and temp[i]>temp[n[-1]]:
                a[n[-1]]=(n[-1]-i)*(-1)
                n.pop()
            n.append(i)
        return a


                


        