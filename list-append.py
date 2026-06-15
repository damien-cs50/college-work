# this demonstrates how the append method can be used to add items to a list
# class on 2/18/26
def main():
    name_list = []

    again = 'Y'

    while again.upper() == 'Y':
        name = input('Enter a name: ')

        name_list.append(name)

        print('Do you want to add another name to the list?')

        again = input('y = yes, anything else = no: ')

    print('Here are the names you entered')

    for name in name_list:
        print(name)

main()
