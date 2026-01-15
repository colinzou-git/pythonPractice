class selectSort:
    def __init__(self, length):
        self.data = []
        self.length = length
        
    def selectSortSimple(self):
        for i in range(self.length - 1):
            min_idx = i  # Index of minimum element
            min_val = self.data[i]
            
            # Find the minimum element in the remaining unsorted portion
            for j in range(i + 1, self.length):
                if self.data[j] < min_val:
                    min_val = self.data[j]
                    min_idx = j
            
            # Swap the minimum element with the current position
            if min_idx != i:
                self.data[i], self.data[min_idx] = self.data[min_idx], self.data[i]
    def selectSortMinMax(self):
        """
        Selection sort that selects both minimum and maximum elements in each pass.
        Places minimum at the beginning and maximum at the end of the unsorted portion.
        Time Complexity: O(n^2)
        Space Complexity: O(1)
        """
        left = 0
        right = self.length - 1
        
        mid = self.length // 2
        for i in range(mid):
            # Find minimum in the unsorted portion [left...right]
            min_idx = left
            max_idx = left
            
            for j in range(left, right + 1):
                if self.data[j] < self.data[min_idx]:
                    min_idx = j
                if self.data[j] > self.data[max_idx]:
                    max_idx = j
            
            # Swap minimum to the left boundary
            if min_idx != left:
                self.data[left], self.data[min_idx] = self.data[min_idx], self.data[left]
                # If max was at left, update max_idx after swap
                if max_idx == left:
                    max_idx = min_idx
            
            # Swap maximum to the right boundary
            if max_idx != right:
                self.data[right], self.data[max_idx] = self.data[max_idx], self.data[right]
            
            # Move boundaries inward
            left += 1
            right -= 1

    def selectSortHeap(self):
        """
        Heap sort using Python's heapq module (min-heap).
        Uses a heap data structure to efficiently find and extract minimum elements.
        Time Complexity: O(n log n)
        Space Complexity: O(n)
        """
        import heapq        
        # Convert the list into a min-heap (smallest element at root)
        # This operation arranges elements to satisfy heap property: parent <= children
        heapq.heapify(self.data)
        print(f"Heapified data: {self.data}")        
        # Create an empty list to store sorted elements
        sorted_data = []        
        # Extract elements one by one from the heap
        # heappop() removes and returns the smallest element (O(log n) operation)
        while self.data:
            # Pop the minimum element from the heap and append to sorted list
            sorted_data.append(heapq.heappop(self.data))        
        # Replace original data with the sorted list
        self.data = sorted_data
    
    def selectSortHeapManual(self):
        """
        Heap sort implemented manually without using heapq module.
        Builds a max-heap and extracts elements in sorted order.
        Time Complexity: O(n log n)
        Space Complexity: O(1) - sorts in-place
        """
        # Helper function to swap elements
        def swap(arr, i, j):
            arr[i], arr[j] = arr[j], arr[i]
        
        # Helper function to move element down the heap (sift down)
        def sift_down(arr, idx, heap_size):
            """Move element at idx down to maintain max-heap property"""
            largest = idx
            left_child = 2 * idx + 1
            right_child = 2 * idx + 2
            
            # Check if left child exists and is larger than parent
            if left_child < heap_size and arr[left_child] > arr[largest]:
                largest = left_child
            
            # Check if right child exists and is larger than current largest
            if right_child < heap_size and arr[right_child] > arr[largest]:
                largest = right_child
            
            # If largest is not the parent, swap and recursively sift down
            if largest != idx:
                swap(arr, idx, largest)
                sift_down(arr, largest, heap_size)
        
        # Build a max-heap (heapify)
        # Start from last non-leaf node and sift down.
        # The root is the largest element. The rest is not yet sorted, although it is a valid max-heap.
        for i in range(self.length // 2 - 1, -1, -1):
            sift_down(self.data, i, self.length)
        print(f"Max-Heap built: {self.data}")
        
        # Extract elements one by one from the heap
        # Move largest element (root) to the end, reduce heap size, and sift down to build a smaller heap. So that the new root is the largest of the remaining elements.
        for i in range(self.length - 1, 0, -1):
            # Swap root (largest) with last element
            swap(self.data, 0, i)
            # Sift down the new root to maintain heap property
            sift_down(self.data, 0, i)

if __name__ == "__main__":
    data = [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]
    s = selectSort(len(data))
    s.data = data
    s.selectSortSimple()
    print(f"selectSortSimple: {s.data}")
    
    data = [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]
    s = selectSort(len(data))
    s.data = data
    s.selectSortHeap()
    print(f"selectSortHeap: {s.data}")
    
    data = [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]
    s = selectSort(len(data))
    s.data = data
    s.selectSortHeapManual()
    print(f"selectSortHeapManual: {s.data}")

    data = [6, 9, 1, 7, 8, 5, 10, 3, 2, 4]
    s = selectSort(len(data))
    s.data = data
    s.selectSortHeapManual()
    print(f"selectSortHeapManual: {s.data}")    