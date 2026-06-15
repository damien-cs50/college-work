# this program reads the NewNames.txt file line by line

def main():
    infile = open(r'/workspaces/226904599/business-programming/NewNames.txt', 'r')

    line1 = infile.readline() # readline adds another blank line to the end of each line
    line2 = infile.readline()
    line3 = infile.readline()

    infile.close()

    print(line1)
    print(line2)
    print(line3)

main()
