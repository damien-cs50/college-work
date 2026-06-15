# numbers read from a file must be converted FROM a string before used in math

def main():
    infile = open(r'/workspaces/226904599/business-programming/Numbers.txt', 'r')

    num1 = int(infile.readline()) # the 'int' function converts them back to integers
    num2 = int(infile.readline())
    num3 = int(infile.readline())

    infile.close()

    total = num1 + num2 + num3

    print('The numbers are:', num1, num2, num3)
    print('The total is:', total)

main()
