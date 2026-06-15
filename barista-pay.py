# class on 3/4/26
# calculates the gross pay for each barista
NUM_EMPLOYEES = 6

def main():
    # create a list to hold employee hours
    hours = [0] * NUM_EMPLOYEES

    # get each employee's hours worked
    for index in range(NUM_EMPLOYEES):
        print('Enter the hours worked by employee ', index+1, ':', sep='')

        hours[index] = float(input())

    # get the hourly pay rate
    pay_rate = float(input('Enter the hourly pay rate: '))

    # display each employee's gross pay
    for index in range(NUM_EMPLOYEES):
        gross_pay = hours[index] * pay_rate

        print('Gross pay for employee', index+1, ': $', format(gross_pay, '.2f'))

main()
