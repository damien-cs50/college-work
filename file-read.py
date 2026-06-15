# this program reads and displays the contents of the NewNames.txt file

def main():
    # open the file NewNames.txt

    infile = open(r'/workspaces/226904599/business-programming/NewNames.txt', 'r')

    # read the file's contents

    file_contents = infile.read()

    # close the file

    infile.close()
    print(file_contents)

main()
