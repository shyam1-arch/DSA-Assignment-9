
"""
Bonus: Additional sorting algorithms for comparison
Selection Sort and Bubble Sort implementations
"""

import time
import random

def selection_sort(arr):
    """
    Selection Sort implementation
    Time Complexity: O(n²)
    Space Complexity: O(1)
    """
    arr_copy = arr.copy()
    n = len(arr_copy)
    
    for i in range(n):
        # Find minimum element in unsorted portion
        min_idx = i
        for j in range(i + 1, n):
            if arr_copy[j] < arr_copy[min_idx]:
                min_idx = j
        
        # Swap with first element of unsorted portion
        arr_copy[i], arr_copy[min_idx] = arr_copy[min_idx], arr_copy[i]
    
    return arr_copy

def bubble_sort(arr):
    """
    Bubble Sort implementation
    Time Complexity: O(n²)
    Space Complexity: O(1)
    """
    arr_copy = arr.copy()
    n = len(arr_copy)
    
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr_copy[j] > arr_copy[j + 1]:
                arr_copy[j], arr_copy[j + 1] = arr_copy[j + 1], arr_copy[j]
                swapped = True
        if not swapped:
            break
    
    return arr_copy

def generate_dataset(size):
    """Generate a random dataset"""
    return [random.randint(1, 1000) for _ in range(size)]

def test_algorithm(name, func, data):
    """Test a single algorithm"""
    print(f"\nTesting {name}...")
    start = time.time()
    sorted_data = func(data)
    end = time.time()
    
    print(f"Time taken: {end - start:.6f} seconds")
    print(f"First 10: {sorted_data[:10]}")
    print(f"Last 10: {sorted_data[-10:]}")
    
    # Verify
    is_sorted = all(sorted_data[i] <= sorted_data[i+1] for i in range(len(sorted_data)-1))
    print(f"Correctly sorted: {is_sorted}")
    
    return end - start

def main():
    print("=" * 60)
    print("BONUS: SELECTION SORT AND BUBBLE SORT")
    print("=" * 60)
    
    # Create dataset
    size = 300
    data = generate_dataset(size)
    print(f"Dataset size: {len(data)} elements")
    print(f"First 20: {data[:20]}")
    
    # Test Selection Sort
    sel_time = test_algorithm("Selection Sort", selection_sort, data)
    
    # Test Bubble Sort
    bub_time = test_algorithm("Bubble Sort", bubble_sort, data)
    
    print("\n" + "-" * 60)
    print("COMPARISON")
    print("-" * 60)
    print(f"Selection Sort: {sel_time:.6f} seconds")
    print(f"Bubble Sort: {bub_time:.6f} seconds")
    
    if sel_time < bub_time:
        print(f"\nSelection Sort was {bub_time/sel_time:.2f}x faster than Bubble Sort")
    else:
        print(f"\nBubble Sort was {sel_time/bub_time:.2f}x faster than Selection Sort")

if __name__ == "__main__":
    main()