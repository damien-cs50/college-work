def main():
    num_days = int(input('For how many days do you have sales?: '))
    sales_file = open(r'/workspaces/226904599/business-programming/Sales.txt', 'w')

    # range goes from 0 to n-1
    # say num_days = 3 --> 0, 1, 2
    # want to start at 1 and end at 3
    for count in range(1, num_days + 1):
        sales = float(input('Enter the sales for day #' + str(count) + ': '))
        # you have to convert the sales figure given by user to a string
        # reason is that it is written out to file as string

        sales_file.write(str(sales) + '\n')

    sales_file.close()
    print('Data written')

main()
