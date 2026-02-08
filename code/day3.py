#整形数据
print(0b100)#二进制数串
print(0o100)#八进制数串
print(100)
print(0x100)

#浮点型数据
print(123.456)
print(1234e2)
print(12.34,567.8)

#字符串数据
print('Hello World')
print("Hello World")

#布尔型数据
print(True)
print(False)

#变量命名惯例
#惯例1：变量名通常使用小写英文字母，多个单词用下划线进行连接。
#惯例2：受保护的变量用单个下划线开头。
#惯例3：私有的变量用两个下划线开头。

#运算符号包括+-*/
#type运算符可以识别出变量类型
a = 100
b = 123.45
c = 'hello, world'
d = True
print(type(a))  # <class 'int'>
print(type(b))  # <class 'float'>
print(type(c))  # <class 'str'>
print(type(d))  # <class 'bool'>

'''
常见的类型转换操作
int()：将一个数值或字符串转换成整数，可以指定进制。
float()：将一个字符串（在可能的情况下）转换成浮点数。
str()：将指定的对象转换成字符串形式，可以指定编码方式。
chr()：将整数（字符编码）转换成对应的（一个字符的）字符串。
ord()：将（一个字符的）字符串转换成对应的整数（字符编码）。
'''

c = '123'
d = '100'
print(int(c, base=16))  # str类型的'123'按十六进制转成int，输出291
print(int(d, base=2))   # str类型的'100'按二进制转成int，输出4