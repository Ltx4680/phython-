user_input=input("请输入数字（输入完所有数字后，按p结束）")
total=0
count=0
while user_input!="p":
    num=float(user_input)
    total+=num
    count+=1
    user_input = input("请输入数字（输入完所有数字后，按p结束）")
if count==0:
    result=0
else:
      result=total/count
print("您输入的数字平均值为"+str(result))