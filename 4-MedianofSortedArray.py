Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> class Solution(object):
...     def findMedianSortedArrays(self, nums1, nums2):
...         """
...         :type nums1: List[int]
...         :type nums2: List[int]
...         :rtype: float
...         """
...         if len(nums1)>len(nums2):
...             nums1,nums2=nums2,nums1
... 
...         m=len(nums1)
...         n=len(nums2)
...         total=m+n
...         half=(total+1)//2
...         lo,hi=0,m
...         while lo<=hi:
...             cut1=(lo+hi)//2
...             cut2=half-cut1
...             l1=nums1[cut1-1]if cut1>0 else float('-inf')
...             r1=nums1[cut1]if cut1<m else float('+inf')
...             l2=nums2[cut2-1]if cut2>0 else float('-inf')
...             r2=nums2[cut2]if cut2<n else float('+inf')
...             if l1<=r2 and l2<=r1:
...                 if total%2==1:
...                     return(max(l1,l2))
...                 return((max(l1,l2)+min(r1,r2))/2.0)
...             elif l1>r2:
...                 hi=cut1-1
...             else:
...                 lo=cut1+1
...         return 0.0
... 
...         
