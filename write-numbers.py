# this program shows how numbers must be converted to strings before written into a text file

def main():
    outfile = open(r'/workspaces/226904599/business-programming/Numbers.txt', 'w')

    num1 = int(input('Enter a number: '))
    num2 = int(input('Enter another number: '))
    num3 = int(input('Enter the last number: '))

    outfile.write(str(num1) + '\n') # the 'str' function converts the number to a string
    outfile.write(str(num2) + '\n')
    outfile.write(str(num3) + '\n')

    outfile.close()
    print('Data written')

main()
