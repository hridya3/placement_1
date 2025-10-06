
def con_square(n):
    size = 2 * n - 1

    for i in range(size):
        for j in range(size):

            top = i
            left = j
            right = size - 1 - j
            bottom = size - 1 - i

            min_dist = min(top, left, right, bottom)
            print(n - min_dist,end="")
        print()


con_square(4)