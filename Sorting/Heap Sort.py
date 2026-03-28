# Heap Sort is a comparison-based sorting algorithm that uses a binary heap data structure to sort elements. 
# The algorithm consists of two main phases: building a max heap from the input data and then repeatedly extracting the maximum element from the heap and rebuilding the heap until it is empty.

# Time Complexity: O(n log n) in all cases (best, average, worst)
# Space Complexity: O(1) (in-place sorting)

def heapify(arr, n, i):
    largest = i
    l = 2*i + 1
    r = 2*i + 2

    if l < n and arr[l] > arr[largest]:
        largest = l
    if r < n and arr[r] > arr[largest]:
        largest = r

    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        heapify(arr, n, largest)

def heap_sort(arr):
    n = len(arr)

    for i in range(n//2 - 1, -1, -1):
        heapify(arr, n, i)

    for i in range(n-1, 0, -1):
        arr[i], arr[0] = arr[0], arr[i]
        heapify(arr, i, 0)

    return arr

arr = [12, 11, 13, 5, 6, 7]
sorted_arr = heap_sort(arr)
print(sorted_arr)
