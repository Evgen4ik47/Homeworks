def multiply(a, b):
    result = 1
    
    if a > b:
        a, b = b, a
    
    for i in range(a, b + 1):
        result *= i
        
    print(result)
    
multiply(10, 5) 