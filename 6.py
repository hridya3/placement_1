
import cmath

def q_root(a, b, c):

    d = b**2 - 4*a*c


    root1 = (-b + cmath.sqrt(d)) / (2*a)
    root2 = (-b - cmath.sqrt(d)) / (2*a)

    return root1, root2


a = 1
b = 2
c = 5

r1, r2 = q_root(a, b, c)
print("Roots are:", r1, "and", r2)