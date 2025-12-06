def mystery():
    num = 10 *3
    
    if num == 10:
        print("num is equals to 10")
        num = num * 10
    if num == 20:
        print("num is equals to 20")
        num = num*20
    if num == 30:
        print("num is equal to 30")
        num = num *30
        
    print(f"The value of num is : {num}")
    return num

mystery()