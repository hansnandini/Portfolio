'''file=open("wallpaper.jpg.webp","rb") as file
print(file.read())

with open("wallpaper.jpg.webp","rb") as file:
    variable=file.read()
    print(variable)

with open("file.txt","r") as file:
    print(file.readline())
    print(file.readline())
    print(file.readline())


with open("file.txt","r") as file:
    for i in range(5):
        print(file.readline(),end=" ")

with open("file.txt","r") as file:
    i=1
    while i<=10:
        i=i+1
        print(file.readline())

with open ("file.txt","r") as file:
    print(file.read())
    file.seek(5,0)
    print(file.read())

with open("file.txt","r") as file:
    print(file.tell())
    file.read(5)
    print(file.tell())

with open("file.txt","r") as file:
    print(file.tell())
    file.read(5)
    print(file.read())

8.
with open("file.txt","r") as file:
    words=file.read()
    count=len(words)
    print(count)

9.
with open("file.txt","r") as file:
    text=file.read()
    count=len(text)
    print("number of charctersin the file",count)

11.
with open("file.txt","a") as file:
    file.write("this line to append on file\n")
    print("file")


2.
file=open("file.txt","w")
file.close()


4.
file=open("file.txt","w")
file.write("this is a sample text")
file.close()
print("file created and text written")


5.
file=open("file.txt","r")
content=file.read()
print(content)
file.close()

6.
file=open("file.txt","w")
file.write("hello python")
file.close()

#copy question
with open("file.txt","r") as file:
    data=file.read()
    with open("data.txt","w") as file2:
        file2.write(data)

import numpy as np
a=np.array([2,3,4,5,6,7])
print(a)
import numpy as np
num=np.array([20*5,40*5,5*5])
print(num*2)
import numpy as np
marks=np.array([35,45,78,80,60,55,34,90])
print(marks.reshape(2,4))
print(marks[1:4])
print(marks[marks>=40])

import numpy as np
num=np.array([20%2,30%2,2%2])
print(num%2)

Marks=np.array([35,45,56,67,80,55,38])
print(np.max(Marks))

Marks=np.array([35,78,67,50,70,20])
print(np.min(Marks))

Marks=np.array([35,78,67,50,70,20])
print(Marks[2])
print(np.average(Marks))


Marks=np.array([[35,45,78,56],[80,60,55,34]])
print(Marks[0,2])

num1=np.array([20,10,4,30,60])
print(np.sort(num1))


import numpy as np
num1=np.array([[2,3,4],[5,6,7]])
num2=np.array([[3,6,7],[3,7,5]])
num3=num1*num2
print(num3)

import pandas as pd

a=pd.Series([10,20,30,40,50],index=['a','b','c','d','e'])
print(a)

import pandas as pd
student_data={
    "name":["piyush","sneha","aarushi","utkarsh","hemant"],
    "marks":[10,20,30,40,50]
}
df=pd.DataFrame(student_data,index=['a','b','c','d','e'])
print(df)


import pandas as pd
employee_data={
    "ID":["101","102","103","104","105"],
    "name":["sneha","aarushi","sheelu","utkarsh","chhavi"],
    "city":["haryana","delhi","pune","goa","mumbai"],
    "age":["20","18","22","25","20"],
    "salary":["10000","20000","22000","30000","12000"],
    "department":["sale marketing","sales","accounter","hr","it"]

}
df=pd.DataFrame(employee_data,index=['a','b','c','d','e'])
print(df)


import pandas as pd 
customers_data={
    "customer name":["sneha","sheelu","dimple","amisha","aarushi"],
     "age":[20,22,20,23,18]

}
df=pd.DataFrame(customers_data,index=['a','b','c','d','e'])
df["city"]=["delhi","mumbai","pune","haryana","chandigarh"]
print(df)

print(df[df["age"]>20])
print(df.head(2))
print(df.tail(2))'''

import pandas as pd
student_data={
    "name":["piyush","sneha","aarushi","utkarsh","hemant"],
    "marks":[10,20,30,40,50]
}
df=pd.DataFrame(student_data,index=['a','b','c','d','e'])
df["age"]=[10,20,30,60,50]
print(df)

df.sort_values("name",ascending=True)
print(df)
df.to_csv("student.csv")
print("pandas imported")
df=pd.read_excel("student.xlsx")
print(df)
























    
    



