import re
strA = "Date: 2024-06-15, // Time: 14:30; Location: Room #101222."
print("Original string:", strA)

ptDate = r"\d{4}-\d{2}-\d{2}"
print(f"Pattern ptDate: {ptDate}")
sA = re.search(ptDate, strA)
print(f"Search Object: {sA.group()}, match position {sA.span()}, start: {sA.start()}, end: {sA.end()}, groups: {sA.groups()}")
fDigit = re.findall(r"[0-9]+", strA)
print(f"Findall digits:{fDigit}, type: {type(fDigit)}")
print(f"Turn list to a string: {"".join(fDigit)}")
print(f"Findall non-alpha and non-digit characters: {re.findall(r'[^a-zA-Z0-9]+', strA)}")
fitA = re.finditer(r"[^a-zA-Z0-9]+", strA)
strN = ""
while fitA:
    item = next(fitA, None)
    if item:
        print(f"Finditer result: {item.group()}, type: {type(item.group())}, at: {item.span()}")
        strItem = item.group()
        strItem = re.sub(r"[/]", "-", strItem, count=0)
        strN = strN + strItem
    else:
        print(strN)
        break
print(f"split: {re.split(r'[:,; ]+', strN)}")
print(f"spint: {re.split(r'[^a-zA-Z0-9]+', strN)}")
print(f". pattern: {re.findall(r'Da.', strA)}")
print(f"* pattern: {re.findall(r'Ti*', strA)}")
print(f".* pattern: {re.findall(r'Ti.*', strA)}")
print(f"* pattern: {re.findall(r'2*', strA)}")
print(f"? pattern: {re.findall(r'2?', strA)}")
print(f"+ pattern {re.findall(r'2+', strA)}")

