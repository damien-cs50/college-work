def main():
    filename = input('Enter the file name: ')

    infile = open(r'/workspaces/226904599/bp-files/' + filename, 'r')

    count = 0
    number = 1

    contents = infile.readline()

    while count <= 9 and contents != '':
        contents = contents.rstrip('\n')

        print(number, ':', contents)

        contents = infile.readline()

        number = number + 1

    infile.close()

main()

# or

def main():
    line = ''
    counter = 0

    filename = input('Enter the file name: ')

    infile = open(r'/workspaces/226904599/bp-files/' + filename, 'r')

    for line in infile:
        counter += 1
        print(counter, end='')
        print(':', end='')

        line = line.rstrip('\n')
        print(line)

    infile.close()

main()
