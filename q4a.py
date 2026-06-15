def main():
    another = 'y'

    scores_file = open(r'/workspaces/226904599/bp-files/Scores.txt', 'w')

    while another == 'y' or another == 'Y':
        print('Enter the following coffee data')

        name = input('Name: ')
        score = int(input('Score: '))

        scores_file.write(name + '\n')
        scores_file.write(str(score) + '\n')

        another = input('Do you want to add another record? Y/y = yes, anything else = no: ')

    scores_file.close()
    print('Data written')

main()
