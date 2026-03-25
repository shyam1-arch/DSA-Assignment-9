 
"""
Merge Sort Implementation
Time Complexity: O(n log n)
Space Complexity: O(n)
"""

import time
import random

def merge_sort(arr):
    """
    Merge Sort algorithm - divides array into halves, sorts them, then merges
    """
    if len(arr) <= 1:
        return arr
    
    # Divide the array into two halves
    mid = len(arr) // 2
    left_half = arr[:mid]
    right_half = arr[mid:]
    
    # Recursively sort both halves
    left_sorted = merge_sort(left_half)
    right_sorted = merge_sort(right_half)
    
    # Merge the sorted halves
    return merge(left_sorted, right_sorted)

def merge(left, right):
    """Helper function to merge two sorted arrays"""
    result = []
    i = j = 0
    
    # Compare elements and merge in sorted order
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    
    # Add remaining elements from left array
    while i < len(left):
        result.append(left[i])
        i += 1
    
    # Add remaining elements from right array
    while j < len(right):
        result.append(right[j])
        j += 1
    
    return result

def generate_dataset(size):
    """Generate a random dataset of specified size"""
    return [random.randint(1, 10000) for _ in range(size)]

def main():
    # Generate dataset with 300+ elements
    size = 500
    print("=" * 60)
    print("MERGE SORT ANALYSIS")
    print("=" * 60)
    
    # Create dataset
    original_data = generate_dataset(size)
    print(f"Dataset size: {len(original_data)} elements")
    print(f"First 10 elements: {original_data[:10]}")
    print(f"Last 10 elements: {original_data[-10:]}")
    
    # Make a copy for sorting
    data_to_sort = original_data.copy()
    
    # Measure sorting time
    print("\nSorting in progress...")
    start_time = time.time()
    sorted_data = merge_sort(data_to_sort)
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