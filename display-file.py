def main():
    filename = input('Enter the file name: ')

    infile = open(r'/workspaces/226904599/bp-files/' + filename, 'r')

    contents = infile.read()

    print(contents)

    infile.close()

main()
