class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        a={}
        n=[]
        for i in nums2:
            while n and i>n[-1]:
                a[n[-1]]=i
                n.pop()
            n.append(i)
        for i in n:
            a[i]=-1
        return [a[i] for i in nums1]


        