# No Sorting Needed
# Time Complexity: O(n)

def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i   # index found
    return -1  # not found

arr = [10, 20, 30, 40, 50]
print(linear_search(arr, 30))  # Output: 2