dic={'chromepet':0,'pallavaram':1,'thirusulam':2,'meenambakkam':3,'mount':4,'guindy':5}
start=input('enter the starting place:').lower()
end=input('enter the ending place:').lower()
gender=input('enter your gender:').lower()
age=int(input('enter your age:'))
price=5
num=dic[end]-dic[start]
fare=price*num
if gender=='female':
    print(f'from:{start}\nto:{end}\nfare:{0}')
elif gender=='male':
    if age>=12:
        print(f'from:{start}\nto:{end}\nfare:{fare}')
    else:
        print(f'from:{start}\nto:{end}\nfare:{fare*20/100}')
else:
    print('no ticket available')