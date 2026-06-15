def main():
    sales_file = open(r'/workspaces/226904599/business-programming/Sales.txt', 'r')

    for line in sales_file:
        amount = float(line)

        print(format(amount, '.2f'))

    sales_file.close()

main()
