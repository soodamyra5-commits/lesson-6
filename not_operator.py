# 1) Store values in `a`, `b`, and `c`.
a=7
b=6
c=6

# 2) Check if `a` is not equal to `b` using `!=` and print the result (True/False).
print(a!=b)
print(not(a!=b))

# 3) Check if `b` is not equal to `c` using `!=` and print the result (True/False).
print(b!=c)
print(not(b!=c))

# 4) Store two strings in `a` and `b`.
a="Amyra"
b="codingal"


# 5) If `a` is not equal to `b`, print a message saying they are different.
if not (a==b):
    print(a,"and",b,"are different")

# 6) Store new numeric values in `a` and `b`.
a=4
b=1

# 7) Check this condition: (a equals 1) is not the same as (b equals 5).
if not((a==4) == (b==9)):
    print("hello")

# - If exactly one of these comparisons is True, the condition becomes True.


# - If the condition is True, print "Hello".

# 8) Take an integer input from the user and store it in `a`.
num=int(input("Enter a number"))

# 9) Check if `a` is not divisible by 2 (remainder is not 0).
if not(num%2==0):
    print("Number is odd")
else:
    print("Number is even ")

# - If true, print that `a` is not an even number (it is odd).