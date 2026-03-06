def linear_search(arr,target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1
numbers = [20,24,7,13,40]
print(numbers)
target = int(input("Enter number to be search:"))
result = linear_search(numbers, target)
if result != -1:
    print("element found at index:" , result)
else:
    print("element not found:")