
    def insert_at(self, index, value):
        
        if index < 0 or index > self.size:
            print("Index di luar jangkauan!")
            return

        
        if self.size == self.capacity:
            self.grow_array()
            
        
        for i in range(self.size - 1, index - 1, -1):
            self.array[i + 1] = self.array[i]
            
        
        self.array[index] = value
        
        
        self.size += 1
        print(f"InsertAt index {index}: {value}")