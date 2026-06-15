def main():
    try:
        hours = int(input('Enter the number of hours worked: '))

        pay_rate = float(input('Enter the hourly rate: '))

        gross_pay = hours * pay_rate

        print('Gross pay: $', format(gross_pay, '.2f'), sep = '')

    except ValueError:
        print('ERROR: Hours worked and rate must be valid integers.')

main()
