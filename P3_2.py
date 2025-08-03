numbers = [2,9,4]
for i in range(len(numbers)):
    for j in range(i,len(numbers)):
        for k in range(j,len(numbers)):
            print((numbers[i],numbers[j],numbers[k]))