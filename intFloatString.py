import ctypes

# print('hello', '''world''')
# x = 42
# y = 3.14
# print(float(x), int(y))

#s = '012345'
# print(s[-1])  # last character
# print(s[-3])  # third from last character
# print(s * 3)
# print(s + '3')
# u = 5
# i = -2
# print(bin(-1))
# print(ctypes.c_uint8(-1).value)  # 255
# print(bin(ctypes.c_uint8(-1).value))  
# print(bin(ctypes.c_uint8(-2).value))  
# 0001
# 1110  revert bits is equivalent to subtracting from all 1s
# 1111 and then add 1 to get the two's complement - which is the negative value. Now the sum of a number and its two's complement is 0 (ignoring overflow)
# print(bin(ctypes.c_uint8(-3).value))  
# tub = (1, 2, 3, 'aa ', 'bb ', 'cc')
# print(tub)
# print('aa ' in tub)
# print(tub[-3] * 3)
# a = 88.8
# b = -66.6
# i = 100
# c = a + b
# e = i + b
# print('a=%f, b=%f, c=%f, i = %d, e=%f' % (a, b, c, i, e))
# print(1.01**365)
# print(0.99**365)
x = input('please input a value:')
print('you input:', x)
print('type of input is', type(x))
x = int(x)
print('after conversion, type of input is', type(x))

##############################################################
# （1）初始化一个字符串变量s，变量的值由学号和姓名这两部分构成。
# （2）取字符串中的最后一个数字字符和最后一个文字字符，分别输出结果。
# （3）从变量s中取出一个片段，该片段包含最后三个数字字符和前一个文字字符，最后输出结果
##############################################################
# (1) 初始化一个字符串变量s，变量的值由学号和姓名这两部分构成
s = "20240001Jason"  # 学号 + 姓名

# (2) 取字符串中的最后一个数字字符和最后一个文字字符，分别输出结果
last_digit = None
last_char = None

for char in reversed(s):
    if last_digit is None and char.isdigit():
        last_digit = char
    if last_char is None and char.isalpha():
        last_char = char
    if last_digit and last_char:
        break

print(f"最后一个数字字符: {last_digit}")
print(f"最后一个文字字符: {last_char}")

# (3) 从变量s中取出一个片段，该片段包含最后三个数字字符和前一个文字字符
# 最后三个数字字符: "001"
# 前一个文字字符: 在"001"之前的文字字符，即"张"
segment = s[-5:-2]  # 取出 "001" 前面的文字和最后三个数字
print(f"片段结果: {segment}")
segment = None
i = 0
for char in s:
    if char.isalpha():
        segment = s[i-3:i]
        break
    i += 1
print(f"片段结果by loop: {segment}")
###############################################################
s = '012345'
print(s[2:5])  # it does not print 5!
print(s[-5:-1])  # it does NOT print the last character!















