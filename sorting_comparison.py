 
"""
Compare all three sorting algorithms on the same dataset
"""

import time
import random
from copy import deepcopy

# Import sorting algorithms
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

def generate_dataset(size):
    """Generate a diverse dataset"""
    dataset = []
    # Random numbers
    dataset.extend([random.randint(1, 10000) for _ in range(size - 100)])
    # Nearly sorted data
    dataset.extend([i for i in range(100, 200)])
    # Reversed data
    dataset.extend([i for i in range(300, 200, -1)])
    # Duplicates
    dataset.extend([42] * 30)
    dataset.extend([99] * 20)
    random.shuffle(dataset)
    return dataset[:size]

def measure_time(sort_function, data, sort_name):
    """Measure execution time of a sorting algorithm"""
    data_copy = deepcopy(data)
    start_time = time.time()
    sorted_data = sort_function(data_copy)
    end_time = time.time()
    execution_time = end_time - start_time
    
    # Verify sorting
    is_sorted = all(sorted_data[i] <= sorted_data[i+1] for i in range(len(sorted_data)-1))
    
    print(f"\n{sort_name}:")
    print(f"  Time: {execution_time:.6f} seconds")
    print(f"  Correctly sorted: {is_sorted}")
    print(f"  First 10: {sorted_data[:10]}")
    print(f"  Last 10: {sorted_data[-10:]}")
    
    return execution_time

def main():
    print("=" * 70)
    print("SORTING ALGORITHMS COMPARISON")
    print("=" * 70)
    
    # Create dataset
    size = 500
    original_data = generate_dataset(size)
    
    print(f"\nDataset created with {len(original_data)} elements")
    print(f"Sample: {original_data[:20]}")
    print(f"Min: {min(original_data)}, Max: {max(original_data)}")
    
    print("\n" + "-" * 70)
    print("PERFORMANCE RESULTS")
    print("-" * 70)
    
    # Test each algorithm
    algorithms = [
        ("Merge Sort", merge_sort),
        ("Quick Sort", quick_sort),
        ("Insertion Sort", insertion_sort)
    ]
    
    results = {}
    for name, func in algorithms:
        time_taken = measure_time(func, original_data, name)
        results[name] = time_taken
    
    # Find fastest algorithm
    print("\n" + "-" * 70)
    print("SUMMARY")
    print("-" * 70)
    
    sorted_results = sorted(results.items(), key=lambda x: x[1])
    for i, (name, time_taken) in enumerate(sorted_results, 1):
        print(f"{i}. {name}: {time_taken:.6f} seconds")
    
    print(f"\nFastest algorithm: {sorted_results[0][0]}")

if __name__ == "__main__":
    main()