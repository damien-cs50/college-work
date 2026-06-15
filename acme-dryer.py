def main():
    startup_message()
    input('Hit "Enter" to see step 1')

    step1()
    input('Hit "Enter" to see step 2')

    step2()
    input('Hit "Enter" to see step 3')

    step3()
    input('Hit "Enter" to see step 4')

    step4()
    print('Finished.')

def startup_message():
    print('This program tells you how to disassemble an ACME dryer')
    print('There are 4 steps')

def step1():
    print('Step 1: Unplug the dryer and move it away from the wall')
    print()

def step2():
    print('Step 2: Remove the 6 screws from the back of the dryer')
    print()

def step3():
    print('Step 3: Remove the back panel from the dryer')
    print()

def step4():
    print('Step 4: Pull the top of the dryer, this comes straight up')

main()
