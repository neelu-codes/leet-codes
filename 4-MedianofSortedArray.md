To find the Median of  2 sorted array :
we can achieve this by brute force but it makes the time complexity as :O(m+n)log(m+n)
so to achieve thee time complexity  of O(log (min(m,n)))we use the concept of binary search.
here we consider 2 sorted arrays and make the cut on 2 sorted arrays such that left half of the cut is smaller than righter side of cut.
to achieve that we must check l1(max element of array1)<r2(min element of array2)
similary works for l2<r1
if the condition fails we have to update the cutss if l1>r2 then we update the hi element where we get the cut1 nd cut2
hi=cut1-1
else the condition be 
lo=cut1+1
 
 if there are odd number of merged sorted arrays :then max value of l1 and l2 are taken 
 if even number then max of l1 and l2 + min value of r1 and r2 by 2
 the function returns a float value.
