# Selection Sort is a simple comparison-based sorting algorithm. It works by repeatedly selecting the smallest (or largest) element from the unsorted portion of the list and swapping it with the first unsorted element. This process is repeated until the entire list is sorted.

# Time Complexity: O(n^2) in all cases (best, average, worst)
# Space Complexity: O(1) (in-place sorting)

def selection_sort(arr):
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i+1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr


arr = [64, 34, 25, 12, 22, 11, 90, 5]
print(selection_sort(arr))