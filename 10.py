
def h_glass(n):

    for i in range(n, 0, -1):
        print(" " * (n - i) + "* " * i)


    for i in range(2, n+1):
        print(" " * (n - i) + "* " * i)


h_glass(5)