class sqList:
    def __init__(self, data, length = 0):
        self.data=[]
        self.data = data
        self.length=length
    def insertSort(self):
        for i in range(self.length - 1):
            t = self.data[i+1]
            j = i 
            while j > -1:
                if t < self.data[j]:
                    self.data[j+1] = self.data[j]
                    self.data[j] = t
                    j -=1
                else:
                    break
    def binInsertSort(self):
        for i in range(self.length - 1):
            t = self.data[i+1]
            j = i
            Lp = 0
            rp = j
            # Binary search to find insertion position
            while Lp <= rp:
                mid = (Lp + rp) // 2
                if t == self.data[mid]:
                    break               
                if t < self.data[mid]:
                    rp = mid - 1
                else:  # t > self.data[mid]
                    Lp = mid + 1
            
            # After binary search, Lp is the correct insertion position
            insert_pos = Lp
            
            # Shift elements to the right to make space
            for m in range(i, insert_pos - 1, -1):
                self.data[m + 1] = self.data[m]
            
            # Insert the element at correct position
            self.data[insert_pos] = t
    
    def shellSortInsert(self, gap):
        """Insertion sort with a given gap"""
        for i in range(gap, self.length):
            t = self.data[i]
            j = i - gap
            while j >= 0 and t < self.data[j]:
                self.data[j + gap] = self.data[j]
                j -= gap
            self.data[j + gap] = t
    
    def shellSort(self, gaps):
        """Shell sort with given gap sequence"""
        for gap in gaps:
            self.shellSortInsert(gap)
if __name__ == "__main__":
    data = [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]
    s = sqList(data, len(data))
    s.insertSort()
    print(f"Insert Sorted: {s.data}")
    
    data.reverse()
    s = sqList(data, len(data))
    s.binInsertSort()
    print(f"sort with binary insert: {s.data}")
    
    data.reverse()
    s = sqList(data, len(data))
    s.shellSort([3, 1])
    print(f"Shell Sort: {s.data}")