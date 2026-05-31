
    def search(self, key):
        for i in range(self.size):
            if self.array[i] == key:
                return i 
        return -1 