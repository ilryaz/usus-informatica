def trans(n):
    bn = bin(n)[2:]

    for _ in range(2):
        sm = 0
        for i in bn:
            sm += int(i)
        bn += str(sm % 2)
    
    return bn

for i in range(78):
    new_i = int(trans(i), 2)
    if new_i > 77:
        print(i)
        break