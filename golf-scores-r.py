def main():
    # open the file
    infile = open(r'/workspaces/226904599/bp-ca/NamesGolf.txt', 'r')

    # read the file contents
    file_contents = infile.read()

    # close the file and print the contents
    infile.close()
    print(file_contents)

main()
