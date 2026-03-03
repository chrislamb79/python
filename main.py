def factorial(num):
    total = 0
    if (num == 0):
        total = 1
    else:
        t = num
        total = num
        while (t > 1):
            total = (total * (t - 1))
            t -= 1
    return total