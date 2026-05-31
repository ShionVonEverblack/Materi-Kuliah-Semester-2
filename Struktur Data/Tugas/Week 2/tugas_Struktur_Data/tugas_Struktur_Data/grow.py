def grow_array(self):
        print(f"   >> (Array Penuh! Mengubah kapasitas: {self.capacity} -> {self.capacity * 2})")
        

        new_capacity = self.capacity * 2
        temp = [0] * new_capacity
        

        self.capacity = new_capacity
        
 
        for i in range(self.size):
            temp[i] = self.array[i]
            

        self.array = temp