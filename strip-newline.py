def main():
    infile = open(r'/workspaces/226904599/business-programming/Friends.txt', 'r')

    line1 = infile.readline()
    line2 = infile.readline()
    line3 = infile.readline()

    print(line1)
    print(line2)
    print(line3)

    print('Strip the new line')

    line1 = line1.rstrip('\n')
    line2 = line2.rstrip('\n')
    line3 = line3.rstrip('\n')

    infile.close()

    print(line1)
    print(line2)
    print(line3)

main()
