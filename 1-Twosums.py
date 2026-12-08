 Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> class Solution(object):
...     def twoSum(self, nums, target):
...         """
...         :type nums: List[int]
...         :type target: int
...         :rtype: List[int]
...         """
...         seen={}
...         for i,num in enumerate(nums):
...             complement=target-num
...             if complement in seen:
...                 return[seen[complement],i]
...             seen[num]=i
...         return[]
