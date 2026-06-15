def main():
    sales_file = open(r'/workspaces/226904599/business-programming/Sales.txt', 'r')

    # read the first line from the file but dont covert to number yet
    # we still need too test for an empty string
    line = sales_file.readline()

    # as long as an empty string is not returned from readline, continue processing
    while line != '': # this checks if we are at the end of the file
        # convert line to a float
        amount = float(line)

        # format and display the amount
        print(format(amount, '.2f'))

        # read the next line
        line = sales_file.readline()

    sales_file.close()

main()
