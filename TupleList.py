#practiceTuple
tup = ('tom', 'green', 123, 'yellow')
print(tup)
print(tup[:])
print(tup[:-1])
print(123 in tup)
for x in tup:
    print(x)
    if type(x) == int:
        print('found a digit:', x)

l = []
for x in tup:
    l.append(x)
print(l)
l = []
ll = []
for x in tup:
    for x in tup:
        l.append(x)
    ll.append(l)
    l = []
print(ll)
print(ll[2][2])  # 123
print('gap line')
print(ll[0:2])  
print(ll[0:2][1])  
print(ll[0:2][1][1])  # 'green'
print('gap line 2')
two_collumns = [row[0:2] for row in ll]
print(two_collumns)
flat_list = [item for row in ll for item in row[0:2]]
print(flat_list)
print('gap line 3')
del(flat_list[-1])
print(flat_list)
flat_list.insert(0, 'start')
print(flat_list)