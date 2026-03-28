# Count Sort is a non-comparison based sorting algorithm that sorts integers by counting the occurrences of each unique value in the input array. 
# It then uses this count to determine the position of each element in the output array.

# Time Complexity: O(n + k) where n is the number of elements in the input array and k is the range of the input values
# Space Complexity: O(n + k) where n is the number of elements in the input

def countingSort(arr):
  max_val = max(arr)
  count = [0] * (max_val + 1)

  while len(arr) > 0:
    num = arr.pop(0)
    count[num] += 1

  for i in range(len(count)):
    while count[i] > 0:
      arr.append(i)
      count[i] -= 1

  return arr

mylist = [4, 2, 2, 3, 1, 6, 5, 2, 3]
mysortedlist = countingSort(mylist)
print(mysortedlist)