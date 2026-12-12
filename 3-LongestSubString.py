Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> class Solution(object):
...     def lengthOfLongestSubstring(self, s):
...         """
...         :type s: str
...         :rtype: int
...         """
...         char_set=set()
...         left=0
...         maxlen=0
...         for right in range(len(s)):
...             while s[right] in char_set:
...                 char_set.remove(s[left])
...                 left+=1
...             char_set.add(s[right])
...             maxlen=max(maxlen,right-left+1)
...         return maxlen
... 
... 
