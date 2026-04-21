import logging
import math

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def binary_search(arr, target):
    left = 0
    right = len(arr) - 1
    logging.info("Starting binary search for %s", target)
    while left <= right:
        mid = (left + right) // 2
        logging.info("left=%s, right=%s, mid=%s, arr[mid]=%s", left, right, mid, arr[mid])
        if arr[mid] == target:
            logging.info("Target found at index %s", mid)
            return mid
        elif arr[mid] < target:
            left = mid + 1
            logging.info("Adjusting left to %s", left)
        else:
            right = mid - 1
            logging.info("Adjusting right to %s", right)
    logging.info("Target not found in the list")
    return -1

data = [2, 4, 6, 8, 10, 12, 14, 16, 18, 20]
target = 14
index = binary_search(data, target)
print("Index of target:", index)