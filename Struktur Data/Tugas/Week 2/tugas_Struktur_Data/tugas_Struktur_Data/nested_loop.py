def main():
    
    num = [[0 for _ in range(5)] for _ in range(4)]
    
    count = 0
    

    for i in range(4):
        for j in range(5):
            num[i][j] = count
            count += 1
        
        
        count = count + 5


    for i in range(4):
        for j in range(5):
            
            print(num[i][j], end=" ")
        
        print()

if __name__ == "__main__":
    main()