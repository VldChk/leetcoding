from collections import Counter


if __name__ == '__main__':
    with open('day1.input', 'r') as f:
        data = [int(x) for x in f.read().strip().split('\n')]
    counter = Counter(data)
    three_most_common = counter.most_common(3)
    three_least_common = counter.most_common()[:-4:-1]
    r_most_common = 1
    for value, count in three_most_common:
        r_most_common *= value
    r_least_common = 1
    for value, count in three_least_common:
        r_least_common *= value
    with open('day1.output', 'w') as f:
        f.write(str(r_most_common) + '\n' + str(r_least_common))
    # Process the input data as needed