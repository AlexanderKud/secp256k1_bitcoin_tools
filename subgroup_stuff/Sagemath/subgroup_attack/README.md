<pre>

- original method for multiplicative group <a href=https://www.mdpi.com/2227-7390/8/10/1645/xml">https://www.mdpi.com/2227-7390/8/10/1645/xml</a>

- here i use additive group search

- points on the elliptic curve over a finite filed form cyclic sets.

- sets of points in each cyclic group will have many subgroups that
  depend on the number of factors making up the number of points on the curve.
  
- different possible combinations of factors create the number of groups that
  can be formed.

- suppose total number of point on the curve has three factors:
  a * b * c
  total 7 subgroups
  1:(a)   4:(a * b)  7:(a * b * c)
  2:(b)   5:(a * c)
  3:(c)   6:(b * c) 
  
  12 (2 * 2 * 3) - prime factors
  
  2  12 : 2 = 6  {6, 12}
  3  12 : 3 = 4  {4, 8, 12}
  4  12 : 4 = 3  {3, 6, 9, 12}
  6  12 : 6 = 2  {2, 4, 6, 8, 10, 12}
  12 12: 12 = 1  {1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12}

- if we pick a point at random, it will most probably be in the largest group.

- we can move that point to a smaller subset group by multiplying it by the other factors.
  
</pre>
