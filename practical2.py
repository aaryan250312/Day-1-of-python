Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
bits = float(input("Enter bits: "))
Enter bits: 2584854
bytes_val = bits / 8
mb = bytes_val / (1024 ** 2)
gb = bytes_val / (1024 ** 3)
tb = bytes_val / (1024 ** 4)
print("MB:"mb)
SyntaxError: invalid syntax. Perhaps you forgot a comma?
print("MB:",mb)
MB: 0.3081386089324951
print("GB:",gb)
GB: 0.00030091661028563976
print("TB:",tb)
TB: 2.938638772320701e-07
bits = float(input("Enter bits: "))

Enter bits: 2554745555455545544544
bytes_val = bits / 8
mb = bytes_val / (1024 ** 2)
SyntaxError: multiple statements found while compiling a single statement
SyntaxError: multiple statements found while compiling a single statement
SyntaxError: invalid syntax








mb
0.3081386089324951
gb
0.00030091661028563976
tb
2.938638772320701e-07
a = 5
b = 10
... 
... a, b = b, a
... 
... print(a)
... 
... print(b)  
... 
SyntaxError: multiple statements found while compiling a single statement
>>> a = 5
>>> b=10
>>> a,b=b,a
>>> print(a)
10
>>> pront(b)
Traceback (most recent call last):
  File "<pyshell#28>", line 1, in <module>
    pront(b)
NameError: name 'pront' is not defined. Did you mean: 'print'?
>>> print(b)
5
