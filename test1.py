class Employee:
    def __init__(self,name,employee_id):
        self.name=name
        self.employee_id=employee_id
    def get_salary(self,salary):
        pass
    def show_info(self):
        print (f"姓名{self.name},工号{self.employee_id}")
class FullTimeEmployeeget_(Employee):
    def __init__(self,name,employee_id,annual_salary):
        super().__init__(name,employee_id)
        self.annual_salary=annual_salary
    def get_salary(self, salary):
        print(f"年薪为50万")
class PartTimeEmployee(Employee):
    def __init__(self,name,employee_id,hourly_rate,hours_worked):
        super().__init__(name,employee_id)
        self.hourly_rate=hourly_rate#一小时价格
        self.hourly_worked=hours_worked#工作时长
    def get_salary(self,salary):
        wages=hourly_rate * hours_worked
        
        
        
    