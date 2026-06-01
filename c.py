import csv
def tot(b):
        da=0.40*b
        hra=0.20*b
        total=b+hra+da
        return total
f=open("d2.csv","w+",newline="")
w=csv.writer(f)
w.writerow(["emp_id","name","basicpay"])
n=int(input("enter no of employees:"))
for i in range(n):
        id=input("enter emp id:")
        na=input("enter name:")
        bp=int(input("enter basicpay:"))
        w.writerow([id,na,bp])
f.seek(0)
r=csv.reader(f)
next(r)
for i in r:
        emp_id=i[0]
        emp_na=i[1]
        sal=float(i[2])
        total=tot(sal)
        print("emp id:",emp_id,"\nemp name:",emp_na,"\nemp sal:",sal,"\ntotal salary",total)
        print()
f.close()