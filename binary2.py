def binary_search(arr, target):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2
        mid_value = arr[mid]

        if mid_value == target:
            return mid
        elif mid_value < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1  

list = [40, 35, 30, 25, 20, 15, 10]
target = 12
index = binary_search(list, target)

print(f"Binary Search: Target {target} found at index {index}")