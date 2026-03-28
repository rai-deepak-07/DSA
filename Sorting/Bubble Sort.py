# Optimized Bubble Sort Algorithm is a simple sorting algorithm that repeatedly steps through the list, compares adjacent elements and swaps them if they are in the wrong order. The optimization is achieved by introducing a flag to track whether any swaps were made during a pass. If no swaps were made, it means the array is already sorted, and the algorithm can terminate early.

# Time Complexity: O(n) in the best case (when the array is already sorted), O(n^2) in the worst and average cases.
# Space Complexity: O(1) (in-place sorting)

def bubble_sort(arr):
    size = len(arr)
    for i in range(size):
        swapped = False
        for j in range(size-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr


arr =  [64, 34, 25, 12, 22, 11, 90, 5]
# arr =  [1,2,3,4]
print(bubble_sort(arr))
