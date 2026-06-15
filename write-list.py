# class on 3/4/26
# this program saves a list of strings to a file
def main():
    cities = ['Dublin', 'Cork', 'Belfast', 'Galway']

    outfile = open(r'/workspaces/226904599/bp-lists/IrishCities.txt', 'w')

    for item in cities:
        outfile.write(item + '\n')

    outfile.close()

main()
