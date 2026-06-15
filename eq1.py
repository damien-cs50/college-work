# write a program that asks the user for the following expenses
# loan payments, insurance, diesel, oil, tires, maintenance
# the program should then display the total monthly cost of these expenses, and then the total annual cost of these

def main():
    print('Enter the costs for the following expenses:')

    # get values from the user
    loan = float(input('Enter the cost of the loan payments: '))
    insurance = float(input('Enter the cost of the insurance: '))
    diesel = float(input('Enter the cost of the diesel: '))
    oil = float(input('Enter the cost of the oil: '))
    tires = float(input('Enter the cost of the tires: '))
    maintenance = float(input('Enter the cost of the maintenance: '))

    # use variable to find total monthly cost
    total_monthly = loan + insurance + diesel + oil + tires + maintenance
    # use variable to find total annual cost
    total_annual = total_monthly * 12

    print()

    print('The total monthly cost of the expenses is', format(total_monthly, '.2f'))

    print()

    print('The total annual cost of the expenses is', format(total_annual, '.2f'))

main()
