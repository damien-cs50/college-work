def main():
    intro()
    cups_needed = int(input('Enter the number of cups: '))
    cups_to_ounces(cups_needed)

def intro():
    print('This program converts measurements from cups to fl oz')
    print('For reference: 1 cup = 8 fl oz')

def cups_to_ounces(cups):
    ounces = cups * 8
    print('That converts to', ounces, 'ounces')

main()
