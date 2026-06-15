def main():
    filename = input('Enter the file name: ')

    infile = open(r'/workspaces/226904599/bp-files/' + filename, 'r')

    count = 0

    contents = infile.readline()

    while count <= 4 and contents != '':
        contents = contents.rstrip('\n')

        print(contents)

        contents = infile.readline()

        count = count + 1

    infile.close()

main()
