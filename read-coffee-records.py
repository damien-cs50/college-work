def main():
    coffee_file = open(r'/workspaces/226904599/bp-files/Coffee.txt', 'r')

    descr = coffee_file.readline()

    while descr != '':
        qty = float(coffee_file.readline())

        descr = descr.rstrip('\n')

        print('Description: ', descr)
        print('Quantity: ', qty)

        descr = coffee_file.readline()

    coffee_file.close()
    print('Data read')

main()
