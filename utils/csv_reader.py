def customer_information_csv(file_path):
    import csv
    data = []
    with open(file_path, newline='') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            data.append((
                row["first_name"],
                row["last_name"],
                row["postal_code"]
            ))
    return data