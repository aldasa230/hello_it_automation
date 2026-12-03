import csv

with open("new_hire.csv", newline="") as f, open("accounts.csv", "w", newline="") as out:
    writer = csv.writer(out)                                  # the hint: csv.writer
    writer.writerow(["name", "username", "email", "department"])

    seen = {}                                                 # base username -> times used

    for row in csv.DictReader(f):
        first = row["first"].strip()
        last = row["last"].strip()

        # 3. Skip blank first or last names
        if first == "" or last == "":
            print(f"WARNING: skipping row with a blank name: {row}")
            continue

        # 2. Number duplicate usernames: jsmith, jsmith2, jsmith3
        username = (first[0] + last).lower()
        seen[username] = seen.get(username, 0) + 1
        if seen[username] > 1:
            username = username + str(seen[username])

        email = f"{username}@alexlab.com"
        name = f"{first} {last}"
        print(f"{name:<14} -> {username:<8} {email} ({row['department']})")

        # 1. Write the results to accounts.csv
        writer.writerow([name, username, email, row["department"]])