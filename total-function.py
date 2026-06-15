# class on 3/4/26
# uses a function to calculate the total of the values in a list
def main():
    numbers = [2,4,6,8,10]

    print('The total is', get_total(numbers))

def get_total(value_list):
    total = 0

    for num in value_list:
        total = total + num

    return total

main()
