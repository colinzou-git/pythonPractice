

def createDictFromList(lst):
    print(dict.fromkeys(lst))    
    print(dict(enumerate(lst)))
    print('comprehension:', {k:v for k,v in enumerate(lst) if v < 8})
    lstK = []
    d = {}
    for k,v in enumerate(lst):
        lstK.append(k)
    d = dict(zip(lstK, lst))
    return d
def removeDupsInplace(lst):
    lst[:] = list(dict.fromkeys(lst))
if __name__ == "__main__":
    lst = [1,2,3,2,1,4,5,3,6,4,7,8,5]
    print('original list:', lst)
    print(f"zip: {createDictFromList(lst)}")
    removeDupsInplace(lst)
    print('list after removing dups:', lst)