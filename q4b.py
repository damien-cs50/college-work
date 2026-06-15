def main():
    infile = open(r'/workspaces/226904599/bp-files/Scores.txt', 'r')

    count = 0
    highscore = 0

    name = infile.readline()

    while name != '':
        count +=1
        score = float(infile.readline())
        if score > highscore:
            highscore = score
            highscorename = name
            highscorename = highscorename.rstrip('\n')
        name = name.rstrip('\n')
        name = infile.readline()

    print('The owner of the high score is:', highscorename)
    print('The highscore is:', highscore)
    print('The number of records is:', count)

    infile.close()

main()
