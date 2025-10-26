import os
a = os.path.join(os.getcwd(),'data')
os.chdir(a)
n = os.listdir()
for i in n:
    p = os.path.join(a,i)
    os.chdir(p)
    k = os.listdir()
    for j in k:
        os.remove(j)
        print(f"delete file : {j}")
