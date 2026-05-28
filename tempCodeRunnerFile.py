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
    elif a[mid]==target:
      print("item found")
    else:
        print("Number found at index:", a[mid])
        break
else:
    print("Number not found")