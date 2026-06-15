weight = float(input('Enter weight of package here: '))

rate1 = weight * 1.5

rate2 = weight * 3

rate3 = weight * 4

rate4 = weight * 4.75

if 0 <= weight <=2:
    print('The shipping charge is $', format(rate1, '.2f'))

elif 2 < weight <=6:
    print('The shipping charge is $', format(rate2, '.2f'))

elif 6 < weight <=10:
    print('The shipping charge is $', format(rate3, '.2f'))

elif 10 < weight:
    print('The shipping charge is $', format(rate4, '.2f'))

else:
    print('Error')
