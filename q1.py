# assume a file containing a series of integers is named numbers.txt and exists on your computer
# write a program that displays all of the numbers in this file

def main():
    infile = open(r'/workspaces/226904599/bp-files/Numbers.txt', 'r')

    contents = infile.read()

    print(contents)

    infile.close()

main()
