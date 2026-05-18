while True:
    decimal = int(input("Enter a decimal number (or -1 to quit): "))
    
    if decimal == -1:
        break
    if decimal == 0:
        print("Binary: 0")
        continue

    binary = ""
    temp_n = decimal
    
    while temp_n > 0:
        remainder = temp_n % 2
        binary = str(remainder) + binary
        temp_n = temp_n // 2
        
    print(f"Binary: {binary}")
