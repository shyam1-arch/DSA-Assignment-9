 
"""
Quick Sort Implementation
Time Complexity: O(n log n) average, O(n²) worst case
Space Complexity: O(log n) for recursion stack
"""

import time
import random

def quick_sort(arr):
    """
    Quick Sort algorithm - picks a pivot and partitions array around it
    """
    if len(arr) <= 1:
        return arr
    
    # Create a copy to avoid modifying original
    arr_copy = arr.copy()
    _quick_sort_helper(arr_copy, 0, len(arr_copy) - 1)
    return arr_copy

def _quick_sort_helper(arr, low, high):
    """Helper function for recursive quick sort"""
    if low < high:
        # Partition the array and get pivot index
        pivot_index = partition(arr, low, high)
        
        # Recursively sort elements before and after partition
        _quick_sort_helper(arr, low, pivot_index - 1)
        _quick_sort_helper(arr, pivot_index + 1, high)

def partition(arr, low, high):
    """
    Partition function for quick sort
    Uses the last element as pivot
    """
    pivot = arr[high]
    i = low - 1  # Index of smaller element
    
    for j in range(low, high):
        # If current element is smaller than or equal to pivot
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    
    # Place pivot in correct position
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1

def generate_dataset(size):
    """Generate a random dataset of specified size"""
    return [random.randint(1, 10000) for _ in range(size)]

def main():
    # Generate dataset with 300+ elements
    size = 500
    print("=" * 60)
    print("QUICK SORT ANALYSIS")
    print("=" * 60)
    
    # Create dataset
    original_data = generate_dataset(size)
    print(f"Dataset size: {len(original_data)} elements")
    print(f"First 10 elements: {original_data[:10]}")
    print(f"Last 10 elements: {original_data[-10:]}")
    
    # Measure sorting time
    print("\nSorting in progress...")
    start_time = time.time()
    sorted_data = quick_sort(original_data)
    end_time = time.time()
    
    # Calculate execution time
    execution_time = end_time - start_time
    
    # Verify sorting
    is_sorted = all(sorted_data[i] <= sorted_data[i+1] for i in range(len(sorted_data)-1))
    
    # Print results
    print("\n" + "-" * 60)
    print("RESULTS")
    print("-" * 60)
    print(f"Time taken: {execution_time:.6f} seconds")
    print(f"Correctly sorted: {is_sorted}")
    print(f"\nFirst 10 sorted elements: {sorted_data[:10]}")
    print(f"Last 10 sorted elements: {sorted_data[-10:]}")
    
    # Print first 50 elements as sample
    print(f"\nSample of sorted data (first 50):")
    print(sorted_data[:50])

if __name__ == "__main__":
    main()