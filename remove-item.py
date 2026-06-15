# this demonstrates the remove method
# class on 2/18/26
def main():
    food = ['apple pie', 'pumpkin pie', 'cherry pie']

    print(food)

    item = input('Which item should I remove?: ')

    try:
        food.remove(item)

        print('Here is the revised list')

        print(food)

    except ValueError:
        print('That item was not found in the list')

main()
