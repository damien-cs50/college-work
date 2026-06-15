# this program gets 3 names from the user and writes them into a file

def main():
    print('Enter 3 names.')

    name1 = input('Friend 1: ')
    name2 = input('Friend 2: ')
    name3 = input('Friend 3: ')

    myfile = open(r'/workspaces/226904599/business-programming/Friends.txt', 'w')

    myfile.write(name1 + '\n')
    myfile.write(name2 + '\n')
    myfile.write(name3 + '\n')

    myfile.close()
    print('Data written to file.')

main()
