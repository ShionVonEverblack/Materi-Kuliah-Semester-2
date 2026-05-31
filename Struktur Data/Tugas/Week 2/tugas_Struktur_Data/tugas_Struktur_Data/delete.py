
    def delete_at(self, index):
        
        if index < 0 or index >= self.size:
            print(" [x] Index tidak valid!")
            return

        print(f"DeleteAt index {index}: Menghapus angka {self.array[index]}")

        
        for i in range(index, self.size - 1):
            self.array[i] = self.array[i + 1]

        
        self.array[self.size - 1] = 0
        self.size -= 1

        
        if self.size == (self.capacity // 2):
            self.shrink_array()