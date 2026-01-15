import os
def fileRW(fname):
    lines = list()
    lines.append('the second line\n')
    lines.append('the 3rd line\n')
    with open(fname, "w+", encoding='UTF-8') as f:
        f.write("the first line \n")
        f.writelines(lines)
        f.seek(0)
        print(f"f.read(): {f.read()}")
        f.seek(0)
        print(f"f.readline(): {f.readline()}")
        print(f"f.readlines(): {f.readlines()}")
        f.seek(0)
        print(f"read two chars: {f.read(2)}")
    with open(fname, 'a+', encoding='UTF-8') as f:
        f.write('the last line\n')
        print(f"appended to {fname}, the current position is {f.tell()}")
        f.seek(20)
        print(f"seek and then read(): {f.read()}")
        print(f"after seek to 20 and read, the current position is {f.tell()}")
    with open(fname, 'r', encoding='UTF-8') as f:
        for lineNum, line in enumerate(f):
            print(f"line {lineNum}: {line.strip()}")
    with open(fname, 'rb') as f:
        byte = f.read(10)
        print(f"first 10 bytes in binary: {byte}")
    
if __name__ == '__main__':
    fileRW('test.txt')
    print(os.listdir('.'))
    os.remove('test.txt')