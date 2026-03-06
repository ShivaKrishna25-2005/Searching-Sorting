def binary_search(arr,target):
    left=0
    right=len(arr)-1
    mid=(left+right) // 2
    while left <= right:
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left=mid+1
        else:
            right=mid+1
    return -1
numbers = [2,12,20,24,40]
print(numbers)
target = int(input("Enter number to be search:"))
result = binary_search(numbers, target)
if result != -1:
    print("element found at index:" , result)
else:
    print("element not found:")
