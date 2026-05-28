#prime number
num=5
is_prime=True
for i in range(2,num):
    if(num%i==0):
        is_prime=False
    if(is_prime):
        print("this is a prime a number")
    elsex:
        print("this is not a prime number")
    
    
rdef is_prime(n):
  for i in range(2,n):
    if(n%i==0):
      return True
res=is_prime(96)
if(res):
  print("this is prime number")
else:
  print("this is not a prime number")
  
  
def is_prime(n):
  for i in range(2,n//2):
    print(i)
    if(n%i==0):
      return False
  return True

res=is_prime(96)
if(res):
  print("this is prime number")
else:
  print("this is not a prime number")

import math
def is_prime(n):
  for i in range(2,int(math.sqrt(n))):
    print(i)
    if(n%i==0):
      return False
  return True

res=is_prime(97)
if(res):
  print("this is prime number")
else:
  print("this is not a prime number")

#to find factorial of a number
def factorial(n):
    if(n==0 or n==1):
        return 1
    return n*factorial(n-1)
print(factorial(6))

#Armstrong
num=122
temp=num
rev=0
while(num):
    rev=rev+(num%10)**(len(str(temp)))
num=num//10
if rev==temp:
    print("armstrong")
else:
    print("not armstrong")
    
#maximum number
a=[1,2,3,4,5]
maximum=0
for item in a:
    if(item>maximum):
       maximum=item
print(maximum) 

#leap year
year=2008
if(year%400==0)or(year%4==0 and year%100!=0):
  print("leap year")
else:
  print("not leap year")  
  
#second maximum number
a=[1,2,3,4,5]
maximum=0
sec_maximum=0
for item in a:
  if(item>=maximum):
    sec_max=maximum
    maximum=item
  elif(item>sec_maximum):
   sec_maximum=item
print(maximum,sec_max)

#fibonacci series
arr=[0,1]
def fibonacci(n):
  if(n==10):
    return
  arr.append(arr[n-1]+arr[n-2])
  fibonacci(n+1)
fibonacci(2)
print(arr)

#to find unique value in a given array
arr=[1,1,2,2,3]
res=0
for each in arr:
  res==each
print(each)

#to print pattrens
for i in range(3,8):
   for j in range(3,8):
       print(i,j)
   print()
   
#mirror copy
a=[4,5,7]
b=a
b[0]=10
b=5
print(a)

#shallow copy
a=[4,5,7]
b=a.copy()
b[0]=10
b=5
print(a,b)

#deep copy
a=[4,5,7]
b=a.deepcopy(a)
b[0]=10
b=[1,2,3]
print(a,b)

#palindrome
text=input("Enter a string:")
if text==text[::-1]:
  print("it is a palindrome")
else:
  print("it is not a palindrome")
  
#reverse  name
name="sri"
reverse_name=name[::-1]
print(reverse_name)
#another approach
name="sri"
print(name[::-1])

#reverse number
num=1234
rev=" "
while(num>0):
    rev=rev+str(num%10)
    num=num//10
print(rev)   

#sets
#mutuable
#used to store  multiple values
#unordered collection
#does not have any indexing
#to delete particular item use remove
#we can sorted in set but we cannot sort
#to add multiple values use update 
#to store sibgle vlaue use add
a=[1,1,2,2,3,4,5]
remove_duplicates=set(a)
print(remove_duplicates)

#to add elements in a set
a=[1,1,2,2,3,4,5]
b=set(a)
print(b)
b.add(10)
print(b)
#to delete from set we use pop()
a=[1,1,2,2,3,4,5]
b=set(a)
print(b)
b.add(10)
b.add(11)
b.add(0)
print(b)
b.pop() #(to delete item from set)
b.pop()
print(b)
b.remove(5) #(to delete particular item)
print(b)
b.discard(20) #(to delete the element which is not in set,but to donot show error use discard)
print(b)
print(len(b)) #(to find length of a set use(len))
print(max(b))
print(min(b))
print(sum(b))
b=sorted(9) #(it does not affect the set it generates the new set)
print(b)
a.any()
print(a)

s1={1,8,9,2,3,4,}
s2={1,8,4}
s1.difference_update(s2)
print(s1,s2)

#to check specific element in a set
s1={2,3,4,5}
if(1 in s1):
  print("True")
else:
  print("False")
  
#list comprehensions
a=[1,2,3,4,5]
b=[item for item in a]
print(b)

#too add the same indexes
a=[1,2,3]
b=[4,5,6]
res=[a[i]+b[j]for i in range(len(a)) for j in range(len(b)) if(i==j)]
print(res)

#to print even numbers in a list
a=[1,2,3]
b=[4,5,6]
res=[a[i]+b[j]for i in range(len(a)) for j in range(len(b)) if(i==j) and (a[i]+b[j]%2==0)]
print(res)

#to print the first letter in a word
words=["react","node","python"]
res=[word[0].upper() for word in words]
print(res)

#key value pairs
words=['a':10,'b':4,'c':3]
res=[key:val for key.val in words.items() if(key=='a')]
print(res)

d=['a':37,'b':76,'c':90,'d':35]
res=(key:val for key,val in d.item() if(val<50))
print(res)
#to print squares
squares=[i*i for i in range(1,5)]
print(squares)
#unique values
unique=(i for i in [1,1,2,2,3,4])
print(tuple(unique))

#generator function
#yield function breaks the function at one time

#decoraters
def is_authenticated(k,is_login=False):
  def wrapper():
    print("tiggered")
  if(is_login):
    k()
  else:
    print("you cant able to acess this page")
  return wrapper
@is_authenticated
def netflix_movies():
  print("kgf 2")
  print("maman")
netflix_movie()
  
  
def is_authenticated(k,is_login=False):
  def wrapper():
    print("triggered")
    if(is_login):
      k()
    else:
      print("you cant able to access this page")
  return wrapper


@is_authenticated
def netflix_movies():
  print("KGF 2")
  print("hi nanna")
  print("bhahubali 2")
  
netflix_movies()
# is_authenticated(netflix_movies) 

#decoraters examplw program
def flower_decoration(fn):
  def wrapper():
    print("🌸🌸🌻🌼🌼🪷🪷🌻")
    print("kalyam started")
    fn()
  return wrapper
@flower_decoration
def ram_mandhir():
 print("gods blessings completed")
 print("next step")
 print("panakam")
 print("bojanallu")
 print("ok god my tummy is full")  
 #ram_mandhir=flower_decoration(ram_mandhir) automatically call
ram_mandhir()  

#patterns
for i in range(1,6):
  print(i * "*")
#by using steps
#step:1 (how many rows & columns)
#step:2 (first row lo yeni stars undali)
#step:3 (stars increasing or decreasing)
#step:4 (how many spaces in first row)
#step:5 (spaces increasing or decreasing)
for i in range(1,6):
  print(i * "*")

#important second approach
for i in range(5):
  stars=""
  for i in range(i+1):
    stars=stars+"*"
  print(stars)
#decreasing  
for i in range(5):
  stars=""
  for i in range(5-i):
    stars=stars+"*"
  
  print(stars)                                                                    //

for i in range(5):
  stars=""
  for k in range(4-i):
    stars=stars+" "
  for j in range(i+1):
    stars=stars+"* "
  print(stars)
  
for i in range(5):
  stars=""
  for k in range(0+i):
    stars=stars+" "
  for j in range(5-i):
     stars=stars+"* "
  print(stars)
  
for i in range(5):
  stars=""
  for j in range(1+i):
    if((i%2==0 and j%2==0 or i%2==1 and j%2==1)):
      stars=stars+"1 "
    else:
      stars=stars+"0 "
  print(stars)
  
def home(n):
  if(n==2):
    return 1
  return n * home(n-1)
print(home)

def reverse_string(s):
    return s[::-1]

#reverse a string
name="sri"
print(name[::-1])

name="sri"
reversed=[::-1]
print(reversed)


a=[1,2,1]
duplicates=set()
non_duplicates=set()
seen=set()
for i in a:
  if i in a :
    duplicates.add(i)
  else:
    non_duplicates.add(i)
    seen.add(i)
print("non_duplicates:",list(non_duplicates))
print("duplicates:",list("duplicates"))
    
#searching algorithms
#(linear algorithms)    
find=5
a=[1,2,3,4,5,6]
for each in a:
  if(each==find):
    print(each,find)
    
target=17
a=[10,11,1,2,13,14,15,16,17,18,19,10]
l=0
r=len(a)-1
mid=(l+r)//2
if(a[mid]<target):
  l=mid+1
elif(a[mid]>target):
  r=mid-1
elif(a[mid]==target):
  print("number found")
  
target = 17
a = [1,2,10,10,11,13,14,15,16,17,18,19]  # sorted list
l = 0
r = len(a) - 1
while l <= r:
    mid = (l + r) // 2
    if a[mid] < target:
        l = mid + 1
    elif a[mid] > target:
        r = mid - 1
    else:
        print("Number found at index:", a[mid])
        break
else:
    print("Number not found")