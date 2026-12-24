name=input("你叫什么名字")
age=input("你今年几岁了？")
print(f"你好，{name}!")
print(f"明年你将年满{int(age) + 1}")
score=int(input("请输入你的分数："))
if score >=60:
    print("及格了！")
else:
    print("再加把劲！")
for i in range(3):
    score=int(input(f"请输入第{i+1}位同学的分数："))
    if score >=60:
        print(f"第{i+1}位同学及格了！")
    else:
        print(f"第{i+1}位同学再加把劲！")
total=0
for i in range(3):
    score=int(input(f"请输入第{i+1}位同学的分数："))
    total=total+score
average=total/3
print(f"平均分是：{average}")    
