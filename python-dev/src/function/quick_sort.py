import sys
import random

sys.setrecursionlimit(100000)

def quick_sort(collection_to_sort):
    if len(collection_to_sort) <= 1:
        return collection_to_sort

    pivot_index = random.randint(0, len(collection_to_sort) - 1)
    pivot_value = collection_to_sort[pivot_index]

    items_lower_than_pivot = []
    items_equal_to_pivot = []
    items_greater_than_pivot = []

    for current_item in collection_to_sort:
        if current_item < pivot_value:
            items_lower_than_pivot.append(current_item)
        elif current_item > pivot_value:
            items_greater_than_pivot.append(current_item)
        else:
            items_equal_to_pivot.append(current_item)

    return (quick_sort(items_lower_than_pivot) +
            items_equal_to_pivot +
            quick_sort(items_greater_than_pivot))