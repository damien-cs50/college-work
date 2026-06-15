def main():
    line = ''
    total = 0
    number = 0

    infile = open(r'/workspaces/226904599/bp-files/Numbers.txt', 'r')

    for line in infile:
        number = float(line)
        total += number

    infile.close()

    print('Sum:', total)

main()
