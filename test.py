class Student:
    def __init__(self,name:str,age:int,student_id:str,grades:list=None):
        if not isinstance(name,(str)):
            raise ValueError("名字不能是其他形式")
        if age<0:
            raise ValueError("年龄不能小于零")
        self.name=name
        self.age=age
        self.student_id=student_id
        self.grades=[]
        if grades is not None:
            for grade in grades:
                if  not isinstance(grade,(int,float)):
                    raise ValueError("成绩是数字")
                if grade<0 and grade>100:
                    raise ValueError("成绩必须在0-100之间")
                self.add_grade(grade)
    @property
    def name(self):
        return self.name
    @name.setter
    def name(self,a):
        if len(a)>0:
            self.name=a
    def get_info(self):
        print(f"姓名{self.name},年龄{self.age},学号{self.student_id}") 
        average=0
        grade+=average
        a=len(grade)
        c=average/a
        if  not isinstance(c,(int,float)):
            raise ValueError("平均数必须是数字")
        print(f"该学生平均成绩为{c}")   
if __name__=="__mian__" :
    student=Student("张三",18,"25420001")
    print("学生信息")
    student.grades=[14,25,66,78,24]
    student.show_info()
    student.grades()