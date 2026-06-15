weight = float(input('Enter weight in pounds: '))

height = float(input('Enter height in inches: '))

bmi = weight * (703/(height * height))

print('Your BMI is', format(bmi, '.2f'))

if 0 < bmi < 18.5:
    print('Your are underweight')

elif 18.5 <= bmi <= 25:
    print('Your weight is optimal')

elif bmi > 25:
    print('You are overweight')

else:
    print('Error')
