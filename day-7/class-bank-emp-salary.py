class BankAccount:
    def __init__(self,account_holder,account_numbner,emp_salary,account_balance,):
        self.account_holder=account_holder
        self.account_numbner=account_numbner
        self.emp_salary=emp_salary
        self.account_balance=account_balance

    def annualSalary(self):
        self.salary=12*self.emp_salary
        return self.salary
            

    def display(self):
        print(self.account_holder)
        print(self.annualSalary())
        print()

e1=BankAccount("hari","ac001",20000,50000)
e1.display()

e1=BankAccount("ramu","ac002",30000,60000)
e1.display()
