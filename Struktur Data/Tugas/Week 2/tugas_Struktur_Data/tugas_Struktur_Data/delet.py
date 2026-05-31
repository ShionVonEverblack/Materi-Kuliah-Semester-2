def pop_back(self):

        if self.size > 0:
            
            self.array[self.size - 1] = 0
            
            
            self.size -= 1
            
           
            if self.size == (self.capacity // 2):
                self.shrink_array() 
        else:
            print("Array sudah kosong, tidak bisa pop_back!")