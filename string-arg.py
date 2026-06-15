# this program demos passing 2 string arguments to a function

def main():
    fname = input('Enter your first name: ')
    lname = input('Enter your last name: ')
    print('Your name reversed is')
    rname(fname, lname)

def rname(first, last):
    print(last, first)

main()
