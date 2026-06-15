def main():
    line = ''
    total = 0
    number = 0
    counter = 0

    infile = open(r'/workspaces/226904599/bp-files/Numbers.txt', 'r')

    for line in infile:
        counter += 1
        number = float(line)
        total += number
        average = total / counter

    infile.close()

    print('Average:', average)

main()
