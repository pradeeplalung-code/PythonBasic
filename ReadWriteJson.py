#  https://stackabuse.com/reading-and-writing-json-to-a-file-in-python/
#  https://www.geeksforgeeks.org/reading-and-writing-json-to-a-file-in-python/
#  https://www.journaldev.com/33182/python-add-to-list
import json

# Read file
myjsonfile = open("jsonfiles\company_type.json", 'r')
jsonData = myjsonfile.read()

# Parse Json file
obj = json.loads(jsonData)
# print(str(obj[0]['COUNTRY_CODE']))

# list =obj[0]['COUNTRY_CODE']
# print(list)

print(len(obj))
data = []

for i in range(len(obj)):
    if (obj[i]['COUNTRY_CODE']) == 'NL':
        print(str(obj[i]['LOCAL_TEXT']))
        data.append(str(obj[i]['LOCAL_TEXT']))
 with open('jsonfiles\GBdata.xls', 'w') as outfile:
    json.dump(data, outfile)
