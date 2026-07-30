## Solution 1 (Using a temporary variable)
x = 12
y = 5

temp = x
x = y
y = temp

print("The value of x is :",x)
print("The value of y is :",y)

## Solution 2(Without using a temporary variable)

p = 17
q = 45

p,q = q,p

print("The value of p is :",p)
print("The value of q is :",q)

