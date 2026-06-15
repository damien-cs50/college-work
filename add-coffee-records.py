def main():
    another = 'y'

    coffee_file = open(r'/workspaces/226904599/bp-files/Coffee.txt', 'w')

    while another == 'y' or another == 'Y':
        print('Enter the following coffee data')

        descr = input('Description: ')
        qty = int(input('Quantity in pounds: '))

        coffee_file.write(descr + '\n')
        coffee_file.write(str(qty) + '\n')

        another = input('Do you want to add another record? Y/y = yes, anything else = no: ')

    coffee_file.close()
    print('Data written')

main()
