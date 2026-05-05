result = []

for x in range(0, 21):
    for y in range(0, 21):
        for z in range(0, 21):
            num = "0" + "1" * x + "2" * y + "3" * z + "0"
            while "00" not in num:
                num = num.replace("01", "220", 1)
                num = num.replace("02", "1013", 1)
                num = num.replace("03", "120", 1)
            
            if num.count("1") == 13 and num.count("2") == 18:
                result.append(x + y + z + 2)

print(max(result))