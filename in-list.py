# class on 2/18/26
def main():
    prod_num = ['V475', 'F987', 'Q143', 'R688']
    search = input('Enter a product number: ')

    if search in prod_num:
        print(search, 'was found in the list')
    else:
        print(search, 'was not found in the list')

main()
