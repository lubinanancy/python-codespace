#employee payroll.py
name=input('enter the employee\'s name:')
id_number=input('enter the employee\'s ID :')
position=input('enter the employee\'s position:')
monthly_salary=float(input('enter the employee\'s monthly_salary:'))
employee=(name,id_number,position,monthly_salary)
gross_pay=employee[3]*12
pf=gross_pay*0.1
net_pay=gross_pay-pf
print("\n\n*****EMPLOYEE PAYROLL******")
print('name:',employee[0])
print('ID:',employee[1])
print('position:',employee[2])
print('monthly salary:',employee[3])
print('Gross pay:',gross_pay)
print('pf:',pf)
print('net pay:',net_pay)
print("***************")
           
           