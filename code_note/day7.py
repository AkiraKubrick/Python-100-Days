#判断素数
for i in range(2,101):
    is_prime=True
    for j in range(2,int(i**0.5)+1):
        if i%j==0:
            is_prime=False
            break
    if(is_prime):
        print('%d is a prime' %(i))

#输出匪波那契数列
i=0;
j=1;
for m in range(1,21):
    print('fibo(%d)=%d' %(m,j))
    j=i+j
    i=j-i

#输出水仙花数
for i in range(100,1000):
    a=i//100
    b=(i//10)%10
    c=i%10
    if(a**3+b**3+c**3==i):
        print('%d是水仙花数' %i)

#百钱百鸡问题
for cock in range(0,100//5+1):
    for hen in range(0,(100-5*cock)//3+1):
        chicken = (100-5*cock-3*hen)*3;
        if(cock+hen+chicken==100):
            print("百钱百鸡问题的一个解是：%d只公鸡 %d只母鸡 %d只小鸡" %(cock,hen,chicken))
