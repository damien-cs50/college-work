# class on 1/28
import os # needed for removal and rename functions

def main():
    found = False

    search = input('Enter the description to search for: ')

    new_qty = float(input('Enter the new quantity: '))

    coffee_file = open(r'/workspaces/226904599/bp-files/Coffee.txt', 'r')
    temp_file = open(r'/workspaces/226904599/bp-files/Temp.txt', 'w')

    descr = coffee_file.readline()

    while descr != '':
        qty = float(coffee_file.readline())

        descr = descr.rstrip('\n')

        if descr == search:
            temp_file.write(descr + '\n')
            temp_file.write(str(new_qty) + '\n')

            found = True

        else:
            temp_file.write(descr + '\n')
            temp_file.write(str(qty) + '\n')

        descr = coffee_file.readline()

    coffee_file.close()
    temp_file.close()

    os.remove(r'/workspaces/226904599/bp-files/Coffee.txt')
    os.rename(r'/workspaces/226904599/bp-files/Temp.txt', r'/workspaces/226904599/bp-files/Coffee.txt')

    if found:
        print('The file was updated')
    else:
        print('The item was not found in the file')

main()
