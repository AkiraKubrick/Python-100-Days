#列表的创建方法:用中括号列举所有元素
items1=[35,12,99,68,55,35]
items2=['Python','Java','Go','Kotlin']
items3=[100,12.3,'Python',True]
print(items1)
print(items2)
print(items3)

#列的构造方法2：使用list构造函数
items4=list(range(0,10))
items5=list("Hello")#使用单括号创建也可以
print(items4)
print(items5)

#列表使用加法+和赋值运算符+=来合并列表
items5=[35,12,99,45,66]
items6=[45,58,29]
items7=['Python','Java','Javascript']
print(items5+items6)
print(items6+items7)
items5+=items6
print(items5)

#列表使用乘法*进行列表重复运算
print(items6*3)
print(items7*2)

#列表使用 in,not in判断元素是否在列表内
print(29 in items6)
print(99 in items6)
print('c++' not in items7)
print('Python' not in items7)

#列表本质是C语言数组，可以使用Python索引进行数据的访问
items8 = ['apple', 'waxberry', 'pitaya', 'peach', 'watermelon']
print(items8[0])   # apple
print(items8[2])   # pitaya
print(items8[4])   # watermelon
items8[2] = 'durian'
print(items8)      
print(items8[-5])  # 'apple'
print(items8[-4])  # 'waxberry'
print(items8[-1])  # watermelon
items8[-4] = 'strawberry'
print(items8)   
print(items8[1:3])     # ['strawberry', 'durian']
print(items8[:3:1])    # ['apple', 'strawberry', 'durian']

#两个列表的关系运算：相等 不相等 比大小(按列表顺序进行元素级别比较)
nums1=[1,2,3,4]
nums2=list(range(1,5))
nums3=list(range(1,10))
print(nums1==nums2)
print(nums1<=nums3)

#列表的遍历:索引遍历法或者直接遍历元素
languages = ['Python', 'Java', 'C++', 'Kotlin']
for index in range(len(languages)):
    print(languages[index])
for language in languages:
    print(language)