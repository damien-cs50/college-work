def main():
    video_file = open(r'/workspaces/226904599/business-programming/Video-times.txt', 'r')

    total = 0.0
    count = 0

    print('Here are the running times for each video')

    for line in video_file:
        run_time = float(line)
        count = count + 1
        print('Video #', count, ':', run_time, sep='')
        total = total + run_time

    video_file.close()

    print('The total running time is: ', total, 'minutes')

main()
