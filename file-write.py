# this program writes 3 lines of data to a file

def main():
    # open a file named 'NewNames.txt'
    # this will create a file under that name in the folder FILES for WRITE only
    # r = raw data, w = write to file

    outfile = open(r'/workspaces/226904599/business-programming/NewNames.txt', 'w')

    # write the names to the file

    outfile.write('Tom\n')      # write Tom to file NewNames.txt and then go to new line
    outfile.write('Jane\n')
    outfile.write('Joe\n')

    # close the file

    outfile.close()
    print('Names are now written to the file.')

main()
