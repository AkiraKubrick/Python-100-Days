#分支结构判断BMI大小
weight=float(input("请输入体重(单位为kg):"))
height=float(input("请输入身高(单位为m):"))
BMI=weight/height**2
if(BMI>=27):
    print(f'您的BMI是{BMI:.2f},属于肥胖范畴')
elif(BMI>=24):
    print(f'您的BMI是{BMI:.2f},说明体重过重')
elif(BMI>=18.5):
    print("你的BMI是%.2f,体重处于正常范围" %(BMI))
else:
    print('你的BMI是%.2f,说明体重过轻' %(BMI))

#使用match和case构造分支结构
status_code=int(input('响应状态码：'))
match status_code:
    case 400: description='Bad request'
    case 401: description='Unauthorized'
    case 403: description='Forbidden'
    case 404: description='Not Found'
    case 405: description='Method Not Allowed'
    case 418: description='I am a teapot'
    case 429: description='Too many requests'
    case _ :description='Unknown status Code'
print('状态码描述：%s' %(description))
