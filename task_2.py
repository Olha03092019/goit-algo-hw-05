def binary_search(arr, x):
    low = 0
    high = len(arr) - 1
    count = 0
    upper_bound = None

    while low <= high:
        count += 1
        mid = (high + low) // 2


        if arr[mid] >= x:
            upper_bound = arr[mid]
            high = mid - 1

        else:
            low = mid + 1
    return count, upper_bound

if __name__ == '__main__':
 array = [2.1, 3.4, 4.5, 10.1, 40.1]
 number = 3.6
 result = binary_search(array, number)
 print(f"Кількість операцій: {result[0]}, верхня межа: {result[1]}")
