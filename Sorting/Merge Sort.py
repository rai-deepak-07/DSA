# Merge Sort is a divide-and-conquer algorithm that breaks down a list into smaller sublists until each sublist contains a single element. Then, it merges those sublists back together in a sorted order.

# Time Complexity: O(n log n) in all cases (best, average, worst)
# Space Complexity: O(n) due to the temporary arrays used for merging

def merge(arr, left, mid, right):
    L = arr[left:mid+1]
    R = arr[mid+1:right+1]

    i = j = 0
    k = left

    while i < len(L) and j < len(R):
        if L[i] <= R[j]:
            arr[k] = L[i]
            i += 1
        else:
            arr[k] = R[j]
            j += 1
        k += 1

    while i < len(L):
        arr[k] = L[i]
        i += 1
        k += 1

    while j < len(R):
        arr[k] = R[j]
        j += 1
        k += 1


def merge_sort(arr, left, right):
    if left < right:
        mid = left + (right - left) // 2
        merge_sort(arr, left, mid)
        merge_sort(arr, mid+1, right)
        merge(arr, left, mid, right)
    return arr


arr = [34,12,32,56,43]
print(merge_sort(arr, 0, len(arr)-1))