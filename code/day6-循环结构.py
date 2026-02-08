import time

#for循环语法
#range(a,b,c)生成起点为a终点为b-1步长为c的序列
for i in range(0,20,3):
    print('%i:hello world' %(i))
    time.sleep(1)

#当循环对应的变量在循环中不需要使用时一般将其设为 _
for _ in range(10):
    i-=1
    print('hello world:%i' %(i))
    time.sleep(1)

#break关键词用于跳出循环,continue关键词用于进入循环下一阶段
