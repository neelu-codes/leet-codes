# LeetCode Solutions

Solutions to programming problems, written in Python.

## Two Sum

File: [`1-Twosums.py`](1-Twosums.py)

Given a list of integers and a target, `Solution.twoSum(nums, target)` returns
the indices of two numbers that add up to the target.

The solution scans the list once and stores previously seen numbers and their
indices in a dictionary. For each number, it checks whether the needed
complement has already been seen.

```python
Solution().twoSum([2, 7, 11, 15], 9)  # Returns [0, 1]
```

**Complexity:** O(n) time and O(n) extra space.

The file contains the `Solution` class for submission to the coding platform;
it does not run an example when executed directly.

Hey this is the manual update of readme i am doing.`