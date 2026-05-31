def shrink_array(self):
        print(f"   [!] Kapasitas terlalu besar. Menyusutkan array: {self.capacity} -> {self.size}")
        
        
        self.capacity = self.size
        
       
        temp = [0] * self.capacity
        
 
        for i in range(self.size):
            temp[i] = self.array[i]
            

        self.array = temp