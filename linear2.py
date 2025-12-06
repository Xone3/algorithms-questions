def linear_search(arr, target):

    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1

list = [20, 18, 15, 10, 8, 5]
target = 10
index = linear_search(list, target)

print(f"Linear Search: Target {target} found at index {index}")