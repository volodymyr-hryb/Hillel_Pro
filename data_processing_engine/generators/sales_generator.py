import csv


def read_sales(filename):
    with open(filename, 'r', encoding='utf-8', newline="") as file:
        reader = csv.reader(file)
        next(reader, None)
        batch = []
        for row in reader:
            batch.append(row)
            if len(batch) == 20:
                yield batch
                batch = []
        if batch:
            yield batch