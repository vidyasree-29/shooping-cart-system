#if ((13 & 1)==0):
#     print("even")
#else:
#    print("odd")    
#print(5^7)    
#print(5<<1)
#print(5<<2)
#print(5<<3)
#print(5>>1)
#print(10>>
# #raining = False
#if(raining):
#    print("take a umbrella")
#else:
#   print("dont take a umbrella")
#n= -10
#if(n>0):
#    print("positive")
#else:
#    print("negative")
n=0
if(n>0):
    print("positive")
elif(n<0):
    print("negative")
else:
    print("neutral")
n=7
for i in range(n):
    for j in range(n):
        if i==0 or j==0 or i==n-1 or j==n-1:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print() '''

#FUNCTIONS:
'''def sum(a,b):
    print("sum",a+b) 
sum(2,3)   '''

#defualt parameters:
'''def sum(a=7,b=8):
    print("sum:",a+b)
sum(a=9)'''  

'''def sum(*total):
    print("sum:",total)
sum(1,2)
sum(1,2,3)
sum(1,2,3,4)
sum(1,2,3,4,5) '''  


#  * means orbitory arguments: we have to use arguments to accepted
'''def Sum(*total):
    print("Sum:",sum(total))
Sum(1,2)
Sum(1,2,3)
Sum(1,2,3,4)
Sum(1,2,3,4,5) '''
#finally output as it is considered accepted is tuple.


#keyword orbitory function:
'''def Sum(**total):
    print("Sum:",total)
Sum(a=1,b=2)
Sum(a=3,b=4) '''   
#finally output considered as dictionary.

#block lo global anni rasthey block lo unnadhi bhayata print avvuthundhi.
''a=10              #global means: outside the block
def sudha_birthday():
 #local means :inside the block
 a=11
     print(a)
sudha_birthday()
print(a)'''


#2,,4,9,16,25 ouput ila ravali.
'''
a=[1,2,3,4,5]
for  i in range(len(a)):
    a[i]=a[i]*a[i]
print(a)      
'''
#i want to double each number:
'''a= [12,3,4,5]
double=lambda num:num*2
print(double(5))'''

# "square num :by using lambda function:  square = lambda num:*+-num":

'''a= [1,2,3,4,5]
double=lambda num:num*num
print(double(5))'''

#"mapping function" square

'''print(list(map(lambda x:x*x,[1,2,3,4,5])))'''

#triple num

'''print(list(map(lambda x:x*x*x,[1,2,3,4,5])))'''

#using filter even num

'''print(list(filter(lambda x:x%2==0,[5,4,3,2,1])))'''

'''print("hello world")'''

"''print(list(filter(lambda x:x%2==0,[5,4,3,2,1])))"""


#square out line   **
                   
"""n = 5
for i in range(n):
    for j in range(n):
        if i==0 or j==0 or i==n-1 or j==n-1:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()"""

   
"""for i in range(1,8):
    print("*" * i)"""



#   03.03.2026
# inbuilt functions: functions that python provides by defualt
# modules: a python file which has some function definitions
#library : collection of modules


#  1.math   : import math

#square root
import math
"""math.sqrt(45)""'
 #factorial
""'print(math.factorial(7))"""

"""math.fabs(-10)"""
#trignometry
#radians: it is a circle divied into many parts
# degrees : angle
"""print(math.sin(math.radians(90)))"""

#log
"""print(math.pow(2,7))
print(math.pi)
print(math.e)
print(math.e,2.718281828459045)"""


#Random: pick a random value -0, 1
#value from a range
#choose a value in the list

#Example:
"""
import random
print(random.random())
print(random.randint(50,100))
print(random.uniform(5,10))"""


#3.list
"""import random
fruits=["apple","orange","grapes","pineapple"]
print(random.choice(fruits))
print(random.sample(fruits,2))"""



"""05/03/26"""

#testing methods:

#strings: a collection of charcters:
"""
print("hello".endswith("o"))

"""

"""s1="tesing methods"
for c in s1:
    print(c)
    if c in "0123456789":
        print("number found")
print("testing121".isalnum) 
print(Upper(s1))"""

#CONVERSIONS METHODS:
"""SWAP CASE: INVERTS ALL CASE OF STRING
UPPER CASE: ALL LETTERS ARE CONVERTED INTO UPPER CASE.
lower case: ALL LETTERS ARE CONVERTED INTO lowER CASE.
capitalize:capitalize of every word in first letter"""

#list methods:
"""append:
extend:
insert:
remove:
pop:
clear:
"""
"""
l1= [1,2,3,4,5]
l1.insert(7,8)
print(l1)
l1.sort(reverse=True)
print(l1)
print(l1)
print(sorted(l1))
"""

#sortin of reversing:
"""i want to sorted list
 """






#manage a shopping list:
"""list=["dishes","soaps","rice","dal","powders","fruits","toys"]
print(list)
list.append("chocolates")
print(list)
i="dishes"
if i in (list):
    list.remove("soaps")
    print(list)
else:
    print("not found")    
print(len(list))"""


           
#cone
"""n=7
for i in range(n):
    for j in range(i):
        if j==0 or j==n-1 or j==i-1:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()    """     


# prime num

"""n=2
count=0
for i in range(1,n+1):
    if(n%i==0):
        count=count+1
if(count==2):
    print("n is prime")
else:
    print("n is not prime")"""

#count 1 to 100
n=100
for n in range(1,100):
    count=0
for i in range(1, n+1):
    if(n%1==0):
        count=count+1 
if(count==2):
   print(count)
    
#Decorators()
def folwer decoration("clinet")
    def wrapper():
    print("flowers")
    clinet()
    print("wedding start")
    return wrapper()
    @flower decoration
    def sri marriage():
    print("sri marriage")
    sri marrige()