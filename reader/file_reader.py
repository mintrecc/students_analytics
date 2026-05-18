import csv



def read_file(filename):

    with open(filename, 'r') as f:
        reader = csv.reader(f, delimiter=',')
        header = next(reader)
        for row in reader:
            yield row

