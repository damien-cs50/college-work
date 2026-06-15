def main():
    rep_cost = float(input('What is the replacement cost of your house?: '))
    cost = insurance_cost(rep_cost)
    print('You should purchase $', format(cost, '.2f'), ' in insurance minimum.', sep='')

def insurance_cost(number):
    insurance = number * 0.8
    return insurance

main()
