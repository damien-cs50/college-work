import circle
import rectangle

AREA_CIRCLE_CHOICE = 1
CIRCUMFERENCE_CHOICE = 2
AREA_RECTANGLE_CHOICE = 3
PERIMETER_RECTANGLE_CHOICE = 4
QUIT_CHOICE = 5

def main():
    choice = 0
    while choice != QUIT_CHOICE:
        display_menu()
        choice = int(input('Enter your choice: '))

        if choice == AREA_CIRCLE_CHOICE:
            radius = float(input('Enter circle radius: '))
            print('The area of the circle is: ', circle.area(radius))

        elif choice == CIRCUMFERENCE_CHOICE:
            radius = float(input('Enter circle radius: '))
            print('The circumference of the circle is: ', circle.circumference(radius))

        elif choice == AREA_RECTANGLE_CHOICE:
            width = float(input('Enter the width: '))
            length = float(input('Enter the length: '))
            print('The area of the rectangle is: ', rectangle.area(width, length))

        elif choice == PERIMETER_RECTANGLE_CHOICE:
            width = float(input('Enter the width: '))
            length = float(input('Enter the length: '))
            print('The perimeter of the rectangle is: ', rectangle.perimeter(width, length))

        elif choice == QUIT_CHOICE:
            print('Exit.')

        else:
            print('ERROR: Invalid selection')

def display_menu():
    print('MENU')
    print('1) area of a circle')
    print('2) circumference of a circle')
    print('3) area of a rectangle')
    print('4) perimeter of a rectangle')
    print('5) QUIT')

main()
