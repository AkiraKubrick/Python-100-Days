#字符串就是由零个或多个字符组成的有限序列

#转义字符/可以让某些特殊字符表示其原本的含义，也可以把一些原本正常的字符变成特殊运算符
s1='\'hello,world!\'' #转义字符让引号正常显示
print(s1)
s2='\\hello,world!\\' #转义字符让\正常显示
print(s2)

#原始字符串，通过在字符串前面添加r开头，让转义字符都失效，引号内框住的字符串直接输出
s1 = '\it \is \time \to \read \now'
s2 = r'\it \is \time \to \read \now'
print(s1)
print(s2)

#字符的特殊表示：在\后面加上一个八进制或者16进制数字来表示字符，不太常用，此处省略

#字符串也是容器类型，可以使用拼接运算符+，重复运算符*，相关的赋值运算符，比较运算和成员判断运算，可以使用len得到其长度大小，可以使用索引和切片操作，具体用法和元组与序列一样，此处省略

#对字符串进行遍历的操作,索引法和直接法
s='hello'
for i in range(len(s)):
    print(s[i])
for elem in s:
    print(elem)

#以下都是字符串数据结构自身带有的方法

#字符串的大小写相关方法
s1='hello,world!'
print(s1.capitalize())#句子首字母大写
print(s1.title())#每个单词的首字母大写
print(s1.upper())#全部首字母大写

s2='GOODBYE'
print(s2.lower())#全部首字母小写

#字符串支持使用find或index操作从前向后进行查找操作，两个操作都支持指定查找起点并返回索引，如果find操作不能找到目标会返回-1,index操作不能找到目标会报错
s = 'hello, world!'
print(s.find('or'))     
print(s.find('or', 9))   # -1
print(s.find('of'))      # -1
print(s.index('or'))     # 8
#还有对应的rfind和rindex操作，其从后向前进行查找，此处省略

#性质判断：startswith endswith isdigit isalpha isalnum
s1 = 'hello, world!'
print(s1.startswith('He'))   # False
print(s1.startswith('hel'))  # True
print(s1.endswith('!'))      # True
s2 = 'abc123456'
print(s2.isdigit())  # False
print(s2.isalpha())  # False
print(s2.isalnum())  # True

#格式调整操作：center中心对齐填充，ljust左对齐填充,rjust右对齐填充,zfill左侧补充0
s='hello,world'
print(s.center(20,'*'))
print(s.ljust(20))
print(s.rjust(20,'~'))
print('aa'.zfill(5))
print('-aa'.zfill(5))

#本讲包含格式化输出的常用控制符表及其输出效果，需要时自行查看

#修剪操作strip,lstrip,rstrip，可以删除字符串两端或一端的指定字符
s1 = '   jackfrued@126.com  '
print(s1.strip()) 
s2 = '~你好，世界~'
print(s2.lstrip('~'))
print(s2.rstrip('~'))

#替换操作replace,可以选择替换前多少个
s = 'hello, good world'
print(s.replace('o', '@'))
print(s.replace('o', '@', 1)) 

#拆分操作符split将字符串拆分成一个字符串序列,可以选择分割符，可以确定要拆分掉多少个对应字符
#合并操作符join,可以将字符串序列合并成一个字符串，可以选择链接符号,其作为连接符的被调用方法，接受的参数是字符串序列，返回拼接后的完整字符串！
s='I love you so much'
s=s.replace(' ','@')
print(s.split('@'))
print(s.split('@',2))

word=s.split('@')
print(''.join(word))
print('abc'.join(word))

#字符编码修改，一般用不到，有需要再看文档或者问AI