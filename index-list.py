# this demonstrates how to get the index of an item in a list
# and then replace that item with a new item
# class on 2/18/26
def main():
    food = ['pizza', 'burgers', 'chips']

    print('Here are the items in the food list')
    print(food)

    item = input('Which item should I change?: ')

    try:
        # get the item's index in the list
        item_index = food.index(item)

        # get the value to replace it with
        new_item = input('Enter the new item: ')

        # replace the old item with the new item
        food[item_index] = new_item

        print('Here is the revised list')
        print(food)

    except ValueError:
        print('That item was not found in the list')

main()
