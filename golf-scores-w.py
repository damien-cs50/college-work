def main():
    # get the number of records to be entered from the user
    num_records = int(input('How many records would you like to enter? '))

    # create the file
    outfile = open(r'/workspaces/226904599/bp-ca/NamesGolf.txt', 'w')

    # loop writing the records for the amount in the range
    for count in range(1, num_records + 1):
        # enter the name
        name = input('Enter the name of the player #' + str(count) + ': ')

        # enter the score
        score = int(input('Enter their score: '))

        # write the name to the file
        outfile.write(name + '\n')

        # write the score to the file
        outfile.write(str(score) + '\n')

    # close the file
    outfile.close()
    print('Data written')

main()
