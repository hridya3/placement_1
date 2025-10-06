

def c_calc(amount):

    denominations = [100, 50, 20, 10, 5, 2, 1]

    print("Amount:", amount)
    for note in denominations:
        count = amount // note
        if count != 0:
            print(str(count) + " * " + str(note))
        amount = amount % note

c_calc(275)