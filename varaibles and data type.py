Python 3.14.0 (tags/v3.14.0:ebf955d, Oct  7 2025, 10:15:03) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #varaible
>>> print(4+7)
11
>>> a=12
>>> print(a)
12
>>> a=12
>>> b=13
>>> print(a+b)
25
>>> a012345678910=200
>>> print(012345678910)
SyntaxError: leading zeros in decimal integer literals are not permitted; use an 0o prefix for octal integers
>>> a012345678910=200
>>> print(a012345678910)
200
>>> city="vij"
>>> print(city)
vij
>>> name="chandana"
>>> print(name)
chandana
>>> colour="black"
>>> print(colour)
black
>>> firstname="chandana"
>>> print(firstname)
chandana
>>> _a=10
>>> pring(a)
Traceback (most recent call last):
  File "<pyshell#20>", line 1, in <module>
    pring(a)
NameError: name 'pring' is not defined. Did you mean: 'print'?
>>> print(_a)
10
>>> first_name="chandana"
>>> print(first_name)
chandana
>>> a,b=12,21
>>> print(a+b)
33
>>> a=32
>>> b=32
>>> print(a+b)
64
>>> email="bchandana034@gmail.com"
>>> print(email)
bchandana034@gmail.com
fname,lname="chandana"+"boppana"
Traceback (most recent call last):
  File "<pyshell#31>", line 1, in <module>
    fname,lname="chandana"+"boppana"
ValueError: too many values to unpack (expected 2)
fname,lname="chandana","boppana"
print(fname+lname)
chandanaboppana
print(fname+""+lname)
chandanaboppana
print(fname+" "+lname)
chandana boppana
print(fname,lname)
chandana boppana
print(fname+lname)
chandanaboppana
city=vij
Traceback (most recent call last):
  File "<pyshell#38>", line 1, in <module>
    city=vij
NameError: name 'vij' is not defined
city="vij"
print(city)
vij
del city
print(city)
Traceback (most recent call last):
  File "<pyshell#42>", line 1, in <module>
    print(city)
NameError: name 'city' is not defined
Name="chandana"
print(Name)
chandana
Age=20
print(Age)
20
AGE=20
print(AGE)
20
#data types
a=1
type(a)
<class 'int'>
b=4.5
type(b)
<class 'float'>
c=5+10j
type(c)
<class 'complex'>
d="chandana"
type(d)
<class 'str'>
\
e='chandana"
SyntaxError: unterminated string literal (detected at line 1)
e='chandana'
type(e)
<class 'str'>
f='''chandana'''
type(f)
<class 'str'>
g=True
type(e)
<class 'str'>
g=True
type(g)
<class 'bool'>
h=False
type(h)
<class 'bool'>
