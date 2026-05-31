def push_back(self, value):
        
        if self.size == self.capacity:
            self.grow_array()  


        self.array[self.size] = value
        
       
        self.size += 1