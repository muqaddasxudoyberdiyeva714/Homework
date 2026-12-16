for i in range(10, 100):
    tub = True

    for j in range(2, i):
        if i % j == 0:
            tub = False
            break

    if tub:
        print(i, end=" ")