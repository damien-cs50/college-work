# class on 3/4/26
# calculates the total of the values in a list
def main():
    numbers = [2,4,6,8,10]

    total = 0

    for value in numbers:
        total = total + value

    print('The total of the elements is', total)

main()
