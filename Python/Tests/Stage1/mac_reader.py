import pandas as pd

# Reading the CSV file
data = pd.read_csv("mac-address-lookup.csv")
# Converting specific columns into lists
mac_full = data['Address Prefix'].tolist()
final_str = ""
count_f = 0
for count, i in enumerate(mac_full):
    final_str += f'"{i}", '
    count_f = count


print(f"const String a[] = {final_str};")