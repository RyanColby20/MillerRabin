def MillerRabinTest(primalityNumber, baseNumber):
    # Function will preform test to determine if a number is prime or composite
    # Based off of the Formulas: n - 1 = 2^k * m and b0 = a^m (mod n)
    n = int(primalityNumber)
    a = int(baseNumber)
    k = 1 
    numerator = n - 1
    denominator = 2 ** k 
    # (n - 1) / (2^k)
    findM = numerator / denominator

    # Find values for k and m 
    while findM % 2 == 0:
        k += 1
        findM = numerator // (2**k)

    m = int(findM)
    b = (a**m) % n
    squaringAmount = 0
    # 0 - Composite
    # 1 - Probably Prime
    while squaringAmount < k:
        if b == 1 and squaringAmount == 0:
            print(f"{n} is probably prime.")
            return 1 
        elif b == 1 and squaringAmount > 0:
            print(f"{n} is composite.")
            return 0
        elif b == -1:
            print(f"{n} is probably prime.")
            return 1
        else:
            b = (b**2) % n 
        squaringAmount += 1
    print(f"{n} is composite.")
    return 0

        

        


if __name__ == '__main__':
    validInput = False
    while not validInput:
        # Inputs from user 
        primalityNumber = input("Please enter a number to be tested for primality: ")
        baseNumber = input("Please select a base number for the test: ")

        if not baseNumber.isdigit() or not primalityNumber.isdigit():
            # Make sure that the inputs are positive integers 
            print("Invalid input: Please enter positive integers only.")

        elif int(baseNumber) > int(primalityNumber) - 2 or int(baseNumber) < 2:
            # Make sure that the base number is within the correct 1 < a < n-1 range 
            print(f"Invalid input: Base number must in the range 1 < base number < {int(primalityNumber) - 1} ")

        else:
            # When inputs are validated, exit loop
            validInput = True

    # Call Miller-Rabin Test once inputs are valid
    MillerRabinTest(primalityNumber, baseNumber)


