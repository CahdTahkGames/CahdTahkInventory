import csv

def csv_to_list_of_dicts(filename):
    csv_data_list = []
    with open(filename, 'r' ) as file:
        reader = csv.DictReader(file)
        for row in reader:
            csv_data_list.append(row)
    return csv_data_list

output_list = csv_to_list_of_dicts("TCGplayer__MyPricing_20251010_051217.csv")

print(output_list[44])
