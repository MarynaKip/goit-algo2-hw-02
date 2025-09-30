def _min_max_rec(arr, left, right):
    if left == right:
        return arr[left], arr[left]
    if left + 1 == right:
        if arr[left] <= arr[right]:
            return arr[left], arr[right]
        else:
            return arr[right], arr[left]

    mid = (left + right) // 2
    minL, maxL = _min_max_rec(arr, left, mid)
    minR, maxR = _min_max_rec(arr, mid + 1, right)

    return min(minL, minR), max(maxL, maxR)

def find_min_max(arr):
    if not arr:
        raise ValueError("Масив має містити хоча б один елемент")
    return _min_max_rec(arr, 0, len(arr) - 1)

print(find_min_max([12, 3, 5, 7, -2, 0, 18, 6, 4, 9]))
print(find_min_max([4, 1]))
print(find_min_max([]))
