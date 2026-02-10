#使用append方法把元素加入列表尾部，使用insert方法把元素插入列表的指定位置
languages = ['Python', 'Java', 'C++']
languages.append('Rust')
print(languages)
languages.insert(2,'Assembly')
print(languages)

#使用remove方法把元素从列表中移除，但如果列表中本来就没有该元素则程序报错，因此移除之前先进行判断

if 'Java' in languages:
    languages.remove('Java')
print(languages)

#pop方法默认删除列表的最后一个元素，其返回值是被其删除的元素，但也可以通过添加入参删除指定位置的元素
language1=languages.pop()
print(languages,language1)
language2=languages.pop(0)
print(languages,language2)

#clear方法可以直接清空列表
languages.clear()
print(languages)

#列表index方法返回元素在列表中的位置，可以添加入参给定查找起始位置；count方法可以统计元素在列表中出现的次数
items = ['Python', 'Java', 'Java', 'C++', 'Kotlin', 'Python']
print(items.index('Python'))
print(items.index('Python',1))
print([items.count('Python'),items.count('C++'),items.count('ASM')])

#sort方法可以进行元素排序，reverse操作可以实现元素的反转
languages=['Python', 'Java', 'Assembly', 'C++', 'Rust']
languages.sort()
print(languages)
languages.reverse()
print(languages)

#列表生成式语法，用循环生成列表
#非常好用，务必要记住
items=[i for i in range(1,100) if i%3==0 and i%5==0]
print(items)

nums1 = [35, 12, 97, 64, 55]
nums2=[enum**2 for enum in nums1]
print(nums2)

nums1 = [35, 12, 97, 64, 55]
nums2=[num for num in nums1 if num>50]
print(nums2)