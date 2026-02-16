#元组是不可变类型，一旦进行初始赋值后就不能再删除添加或修改
t=(12,34,56,78,90)
print(type(t))
#元组支持len操作查询长度
print(len(t))
#元组支持使用索引访问
print(t[1])
print(t[::2])
#可以使用in not in运算符
print(12 in t)
print(34 not in t)
#可以使用拼接运算符+和重复运算符*
t2=t+t
print(t2)
t3=t*3
print(t3)
#可以使用比较运算符:等于，不等于，大于小于等
print(t2==t3)

#特别注意！！！()表示空元组，但是如果元组中只有一个元素，需要加上一个逗号，否则()就不是代表元组的字面量语法，而是改变运算优先级的圆括号，所以('hello', )和(100, )才是一元组，而('hello')和(100)只是字符串和整数。
a=()
print(type(a))
b=('hello')
print(type(b))
c=(100)
print(type(c))
d=('hello',)
print(type(d))
e=(100,)
print(type(e))

#以下是元组的操作创建和分离操作：打包（只会生成元组）和解包
#解包的时候如果元素的个数不错会导致报错
a=1,10,100
print(a)
i,j,k=a
print(i,j,k)

#使用星号表达式，我们可以让一个变量变成列表，其中可以包含大于等于0个元素
a=1,10,100,1000

i,j,*k=a
print(i,j,k)
i,*j,k=a
print(i,j,k)
*i,j,k=a
print(i,j,k)

i,*j=a
print(i,j)
*i,j=a
print(i,j)
#序列中可以包含一个或者零个元素
i, j, k, *l = a
print(i, j, k, l)
i, j, k, l, *m = a
print(i, j, k, l, m) 

#语法对于所有容器类型的数据结构都可以使用
a,b,*c=range(1,10)
print(a,b,c)
a,*b,c='hello'
print(a,b,c)

#交换变量的值语法,仅能用于两个或者三个变量之间的相互交换，更多数量的变量进行交换必须要使用打包+解包的操作
a,b=b,a
a,b,c=b,c,a

#元组相比列表的特点：因为是不可变类型，适合多线程环境且在创建时间上比可变类型快

#元组可以和列表使用list tuple进行强制类型转换
a=(1,10,100,1000)
b=['ASM','C++','Matlab','Python']
print(list(a))
print(tuple(b))