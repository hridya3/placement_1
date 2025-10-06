
def power_sum(n, p):
    if n == 0:
        return 0
    return (n % 10) ** p + power_sum(n // 10, p)

def is_armstrong(n):
    return n == power_sum(n, len(str(n)))

def armstrong_range(start, end):
    if start > end:
        return
    if is_armstrong(start):
        print(start, end=" ")
    armstrong_range(start + 1, end)

armstrong_range(100,1000)