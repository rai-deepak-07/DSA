# Quick Sort is a popular sorting algorithm that follows the divide-and-conquer approach. 
# It works by selecting a 'pivot' element from the array and partitioning the other elements into two sub-arrays, according to whether they are less than or greater than the pivot. The sub-arrays are then sorted recursively.

# Time Complexity: O(n log n) on average and O(n^2) in the worst case (when the smallest or largest element is always chosen as the pivot).
# Space Complexity: O(log n) on average due to recursive stack space, but can be O(n) in the worst case.

def partition(arr, low, high):
    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        if arr[j] < pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i+1], arr[high] = arr[high], arr[i+1]
    return i+1

def quick_sort(arr, low=0, high=None):
    if high is None:
        high = len(arr) - 1
        
    if low < high:
        pi = partition(arr, low, high)
        quick_sort(arr, low, pi-1)
        quick_sort(arr, pi+1, high)
    return arr

arr = [110, 33, 45, 21, 32, 90]
quick_sort(arr)
print(arr)
