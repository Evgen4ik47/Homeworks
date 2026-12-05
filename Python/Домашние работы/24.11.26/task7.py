def is_lucky(num):
    if num < 100000 or num > 999999:
        return False
    
    num_str = str(num)

    part1 = int(num_str[0]) + int(num_str[1]) + int(num_str[2])
    part2 = int(num_str[3]) + int(num_str[4]) + int(num_str[5])     
    
    return part1 == part2

print(is_lucky(123321))