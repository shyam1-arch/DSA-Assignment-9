 
"""
Test sorting algorithms with different types of datasets
"""

import time
import random

# Include the sorting algorithms here (same as above)
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)

def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result

def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    arr_copy = arr.copy()
    _quick_sort_helper(arr_copy, 0, len(arr_copy) - 1)
    return arr_copy

def _quick_sort_helper(arr, low, high):
    if low < high:
        pivot_index = partition(arr, low, high)
        _quick_sort_helper(arr, low, pivot_index - 1)
        _quick_sort_helper(arr, pivot_index + 1, high)

def partition(arr, low, high):
    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1

def insertion_sort(arr):
    arr_copy = arr.copy()
    for i in range(1, len(arr_copy)):
        key = arr_copy[i]
        j = i - 1
        while j >= 0 and arr_copy[j] > key:
            arr_copy[j + 1] = arr_copy[j]
            j -= 1
        arr_copy[j + 1] = key
    return arr_copy

def create_datasets():
    """Create different types of datasets for testing"""
    size = 300
    datasets = {}
    
    # Random dataset
    datasets["Random"] = [random.randint(1, 10000) for _ in range(size)]
    
    # Nearly sorted dataset (90% sorted, 10% random)
    nearly_sorted = list(range(size))
    for _ in range(size // 10):
        i, j = random.sample(range(size), 2)
        nearly_sorted[i], nearly_sorted[j] = nearly_sorted[j], nearly_sorted[i]
    datasets["Nearly Sorted"] = nearly_sorted
    
    # Reversed dataset
    datasets["Reversed"] = list(range(size, 0, -1))
    
    # Duplicate-heavy dataset
    datasets["Many Duplicates"] = [random.choice([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]) for _ in range(size)]
    
    # Small range dataset
    datasets["Small Range"] = [random.randint(1, 100) for _ in range(size)]
    
    return datasets

def main():
    print("=" * 70)
    print("TESTING WITH DIFFERENT DATASET TYPES")
    print("=" * 70)
    
    # Create all datasets
    datasets = create_datasets()
    
    # Algorithms to test
    algorithms = {
        "Merge Sort": merge_sort,
        "Quick Sort": quick_sort,
        "Insertion Sort": insertion_sort
    }
    
    # Test each dataset with each algorithm
    for dataset_name, dataset in datasets.items():
        print(f"\n{'-' * 70}")
        print(f"DATASET: {dataset_name} (size: {len(dataset)})")
        print(f"{'-' * 70}")
        
        # Show sample
        print(f"Sample: {dataset[:15]}")
        print(f"Min: {min(dataset)}, Max: {max(dataset)}")
        
        for algo_name, algo_func in algorithms.items():
            # Time the sorting
            data_copy = dataset.copy()
            start = time.time()
            sorted_data = algo_func(data_copy)
            end = time.time()
            
            print(f"  {algo_name:15} : {end-start:.6f} seconds")
        
        # Also show Python's built-in sort for reference
        data_copy = dataset.copy()
        start = time.time()
        sorted(data_copy)
        end = time.time()
        print(f"  {'Python sort':15} : {end-start:.6f} seconds (reference)")

if __name__ == "__main__":
    main()