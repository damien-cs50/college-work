def main():
    # get wall space and paint price from user
    wall_space = float(input('Enter the square feet of wall space to be painted: '))
    paint_price = float(input('Enter the price of the paint per gallon: '))

    # formulas for gallons of paint, hours of labor, labor charges, cost of the paint, and the total cost
    gallons_paint = wall_space / 112
    hours_labor = gallons_paint * 8
    labor_charges = hours_labor * 50
    paint_cost = gallons_paint * paint_price
    total_cost = paint_cost + labor_charges

    # print results
    print('Gallons of paint required: ', format(gallons_paint, '.2f'))
    print('Hours of labor required: ', format(hours_labor, '.2f'))
    print('Total cost of the paint: ', format(paint_cost, '.2f'))
    print('Total labor charges: ', format(labor_charges, '.2f'))
    print('Total cost of the paint job: ', format(total_cost, '.2f'))

main()
