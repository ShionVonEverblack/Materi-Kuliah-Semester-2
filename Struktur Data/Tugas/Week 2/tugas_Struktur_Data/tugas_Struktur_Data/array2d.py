def main():
    
    num = [
        [0, 1, 2, 3, 4],
        [10, 11, 12, 13, 14],
        [20, 21, 22, 23, 24],
        [30, 31, 32, 33, 34]
    ]


    print(num[0][2])
    print(num[3][1])
    print(num[1][4]) 


    num[2][3] = 100
    
    
    print(num[2][3])

if __name__ == "__main__":
    main()