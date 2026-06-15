def main():
    found = False

    search = input('Enter a coffee description to search for: ')

    coffee_file = open(r'/workspaces/226904599/bp-files/Coffee.txt', 'r')

    descr = coffee_file.readline()

    while descr != '':
        qty = float(coffee_file.readline())

        descr = descr.rstrip('\n')

        if descr == search:
            print('Description: ', descr)
            print('Quantity: ', qty)
            print()

            found = True

        descr = coffee_file.readline()

    coffee_file.close()

    if not found:
        print('Item not found in file')

main()
