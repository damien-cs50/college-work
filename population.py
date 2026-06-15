def main():
    # set pre-determined variables to 0
    day_approx = 0
    new_pop = 0

    # get the starting number of organisms from the user
    start_num = int(input('Enter the starting number of organisms: '))

    # get the average daily population increase as a percentage from the user
    avg_increase = float(input('Enter the average daily population increase as a percentage: '))

    # get the number of days the organisms will be left to multiply from the user
    num_days_mult = int(input('Enter the number of days the organisms will be left to multiply: '))

    # formatting text for the output
    print('Day Approximate', '\t', 'Population')

    # loop through the total amount of days
    for number in range(1, num_days_mult + 1):
        # add one day at a time
        day_approx = day_approx + 1

        # convert percentage to decimal
        real_increase = (avg_increase / 100) + 1

        # adjust new population per day
        new_pop = new_pop + start_num

        # if statement to check if past day 1
        if new_pop > start_num:
            # prevents double counting of the starting population
            new_pop = new_pop - start_num

            # adjusts new population accordingly
            new_pop = new_pop * real_increase

        # print results
        print(day_approx, '\t', '\t', '\t', format(new_pop, '.2f'))

main()
