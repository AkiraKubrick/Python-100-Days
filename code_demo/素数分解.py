import math

def find_factor(num):
    prime_factor=[]
    if(num==0 or abs(num)==1):
        print('%d不能进行质数分解' %(num))
        return prime_factor
    if(num<0):
        num=-num
        prime_factor.append(-1)
    num_cache=num
    prime_table=[2]
    while(num_cache%2==0):
        prime_factor.append(2)
        num_cache//=2
        if(num_cache==1):
            return prime_factor
    for i in range(3,math.isqrt(num)+1,2):
        find_prime=True
        for j in prime_table:
            if i%j==0:
                find_prime=False
                break
            if(j**2>i):
                break
        if find_prime:
            prime_table.append(i)
            while(num_cache%i==0):
                prime_factor.append(i)
                num_cache//=i
                if(num_cache==1):
                    return prime_factor
    prime_factor.append(num_cache)
    return prime_factor


num=int(input('请输入你想要进行质因子分解的整数(请输入整数，输入负数在因子中会保留-1):'))
prime_factor=find_factor(num)
print('分解得到的质数因子为:',prime_factor)