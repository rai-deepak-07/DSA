# arr = [10, 933, 90, 76, 63, 25, 45, 36, 28, 14]

def bucket_sort(arr):
    bucket_count = len(arr)     # 10
    buckets = [[] for _ in range(bucket_count)]     # [[], [], [], [], [], [], [], [], [], []]

    min_val = min(arr)      # 10
    max_val = max(arr)      # 993
    range_val = max_val - min_val + 1   # 984

    for num in arr:
        index = (num - min_val) * bucket_count // range_val
        if index == bucket_count:
            index -= 1
        buckets[index].append(num)

    for bucket in buckets:
        bucket.sort()

    result = []
    for bucket in buckets:
        result.extend(bucket)

    return result

# Example
arr = [10, 933, 90, 76, 63, 25, 45, 36, 28, 14]
arr = bucket_sort(arr)
print("Sorted:", arr)