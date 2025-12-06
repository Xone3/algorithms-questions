def linear_search(arr, target):

    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1

list = [2, 5, 7, 9, 12, 15]
target = 9
index = linear_search(list, target)

print(f"Linear Search: Target {target} found at index {index}")