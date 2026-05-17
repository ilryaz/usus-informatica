with open("/home/ilryaz/dev/python/usus-informatica/9/huy.txt") as file:
    counter = 0
    
    for line in file:
        numbers = [int(i) for i in line.split()]
        
        if len(numbers) == len(set(numbers)):
            mx, mn = max(numbers), min(numbers)
            sm = sum(i for i in numbers if i not in (mx, mn))
            if 3 * (mx + mn) <= 2 * sm:
                counter += 1
    
    print(counter)