 
"""
Insertion Sort Implementation
Time Complexity: O(n²)
Space Complexity: O(1)
Best for: Small datasets or nearly sorted data
"""

import time
import random

def insertion_sort(arr):
    """
    Insertion Sort algorithm - builds sorted array one element at a time
    """
    # Create a copy to avoid modifying original
    arr_copy = arr.copy()
    
    for i in range(1, len(arr_copy)):
        key = arr_copy[i]
        j = i - 1
        
        # Move elements greater than key one position ahead
        while j >= 0 and arr_copy[j] > key:
            arr_copy[j + 1] = arr_copy[j]
            j -= 1
        
        arr_copy[j + 1] = key
    
    return arr_copy

def generate_dataset(size):
    """Generate a random dataset of specified size"""
    return [random.randint(1, 10000) for _ in range(size)]

def main():
    # Generate dataset with 300+ elements
    size = 500
    print("=" * 60)
    print("INSERTION SORT ANALYSIS")
    print("=" * 60)
    
    # Create dataset
    original_data = generate_dataset(size)
    print(f"Dataset size: {len(original_data)} elements")
    print(f"First 10 elements: {original_data[:10]}")
    print(f"Last 10 elements: {original_data[-10:]}")
    
    # Measure sorting time
    print("\nSorting in progress...")
    start_time = time.time()
    sorted_data = insertion_sort(original_data)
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
