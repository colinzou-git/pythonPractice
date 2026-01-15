#practiceDicSet
d = {'a': 1, 'b': 2, 'c': 3}
print(d, "len of d is:", len(d))
print(d.keys())
print(d.values())
print(d.items())
for k in d:
    print(k, '->', d[k])
for k, v in d.items():
    print(k, '=>', v)
for i, (k, v) in enumerate(d.items()):
    print(i, '::', (k, v))
    print(k, '==', v)
for i, x in enumerate(d.items()):
    print(i, '::', x)
    print(x[0], '==', x[1])

print('gap line for dict insert')
d['e'] = 5
print(d)
d['d'] = 4
print(d)

print('gap line for dict sort')
print(dict(sorted(d.items())))
print(dict(sorted(d.items(), reverse=True)))
print(dict(sorted(d.items(), key=lambda x: x[1]))) # sort by value
sorted_d = dict(sorted(d.items(), key=lambda x: x[1], reverse=True)) # sort by value descending
print(sorted_d)

print('gap line for set')
s = set([5, 1, 2, 3, 2, 1])
print(s)
s = {5, 1,1,2,3,2,1}
print(s)
s.add(4)
s.remove(2)
for x in s:
    print(x)