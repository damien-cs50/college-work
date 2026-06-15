# at dbs, the tuition for a full time student is 10000 euros per semester
# it has been announced that tuition will be increased by 3% each year for the next 5 years
# write a program with a loop that projects the tuition for the next five years

def main():
    # establish variables for the three factors used in the calculation
    current_tuition = 10000
    years = 5
    increase = 1.03
    # create for loop to automatically calculate projected tuition
    for count in range(1, years + 1):
        # formula to keep rolling over the new tuition
        current_tuition = current_tuition * increase

        print('Projected tuition for year', count, 'is', format(current_tuition, '.2f'), 'euros per semester')

main()
