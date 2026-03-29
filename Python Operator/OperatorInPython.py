print("Operator in Python : 1. Arithmetic Operator, 2. Logical Operator, 3. Relational Operator.")
print("Arithmetic Operator(+,-,*,/,%)")
a=10
b=30
print(a+b) # General Addition Style
print(a+a) # General Addition Style
print("===========================")
print("Here Value of a and b is ") # Display Style
print(a,b)
print("===========================")
a=a+b+40
print(a)    # Difference Addition Style
print(a+b) # Difference Addition Style
print(a+b+a+a-b-b-b+a+a+a+a+a+b) # Difference Addition Style
print("===========================")
print("Here Value of a and b is ")
print(a,b) # Display Style
print("===========================")
print("===========================")
c=110
d=30
print("===========================")
print("Here Value of c and d is ") # Display Style
print(c,d)
c=c-d
print(c-d) # General Subtraction Style
print(c) # Difference Subtraction Style
c=c-d+d+d+d+d+d+d
print(c) # Difference Subtraction Style
c=c-(d+d+d+d+d+d+d)
print(c) # Difference Subtraction Style
print(c-(c-d)) # Difference Subtraction Style
d=d+d+d+d
print(c-(c-d)) # Difference Subtraction Style
e=34
f=5
print("Here Value of j and k is ")
print(e,f)
print("=================================")
print("=================================")
print(e*f) # General Multiplication Style
e=e*e*e*f
print(e) # Difference Multiplication Style
e=e+1
print(e) # Difference Multiplication Style
e=e-e*(e*f)
print(e) # Difference Multiplication Style
print("Here Value of j and k is ")
print(e,f)
print("=================================")
print("=================================")
j=300
k=10
print("Here Value of j and k is ")
print(j,k)
j=(j+j+j)-(k*k*k)
print(j/k)
print((j*j)/(k*k))
print((j/k)*(j/k)*(j/k)*(j/k))
print("Here Value of j and k is ")
print(j,k)
print("=================================")
print("=================================")
print("=================================")
print("=================================")
print("Logical Operator (<,>,<=,>=,==,=)")
l=10
m=12
n=13
o=10
p=8
q=12
r=14
print(l>m>n) # Result False
print(l<m>n) # Result False
print(l>m<n) # Result False
print(l<m<n) # Result True
print(l==o<m<n) # Result True
print(l==o<m+m>n) # Result True
print(l==o<(m+m)>n) # Result True
print(l==o<(m*m)>n) # Result True
print(l==o>(m-m)<n) # Result True
print(l==o<(m/m)>n) # Result False
print(l==o>(m/m)<n) # Result True
print(l==o<(m%m)>n) # Result False
print(l==o>(m%m)<n) # Result True
print(p<l<m==q<n<r) # Result True
print(p<l<m!=q<n<r) # Result False
print(p<l<=m==q<n<r) # Result True
print(p>=l<m==q<n<r) # Result False
print("=================================")
print("=================================")
print("=================================")
print("=================================")
print("Logical Operators (&(and),|(or))")
s=True
t=False
u=True
print(s&t) # General boolean Style
print(t|s)
print(s|t) # General boolean Style
print(t&t)
print(t|t)
print(s&s)
print(s|s)
print(s|s&t|t) # Different boolean Style
print(s|u|s&t) # Different boolean Style
print(t&t&t&t|u|u|u|s|u|t) # Different boolean Style
print(u|t) # General boolean Style
print(t|u) # General boolean Style
