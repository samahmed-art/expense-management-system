# import json
# from collections import Counter
# All_adds=[]
# x=True
# try:
#     with open("All_adds.json", "r") as f:
#         All_adds = json.load(f)
# except FileNotFoundError:
#     pass

# while x :
#     print ("""===== expense management system=====
# 1- Add income
# 2- Add expense
# 3- view all
# 4- edit operation
# 5- delete operation
# 6- search
# 7- statistics
# 8- filter
# 9- exit

# """)
#     operation= input("enter the number of the operation: ")
    
#     match operation:
#      case "1":
#       fixed_keys = [ "amount", "catigroy", "descrition", "time"]

#       income_data = {"Type": "income" ,"id":All_adds.__len__() + 1}
#       print("--- Please fill in the details --- \n")
#       for key in fixed_keys:
#         value = input(f"Enter value for '{key}': ")
#         income_data[key] = value
      
#       final_json = json.dumps(income_data, indent=4)
#       All_adds.append(final_json)
#       print("\n--- result---")
#       print(final_json)
#      case "2":
#         expense_data = {"Type": "expense" ,"id":All_adds.__len__() + 1}
#         print("--- Please fill in the details --- \n")
#         for key in fixed_keys:
#             value = input(f"Enter value for '{key}': ")
#             expense_data[key] = value
#         final_json = json.dumps(expense_data, indent=4)
#         All_adds.append(final_json)
#         print("\n--- result---")
#         print(final_json)
#      case "3":
#         for item in All_adds:
#             data = json.loads(item)
#             num=data["id"]
#             type=data["Type"]
#             amount=data["amount"]
#             category=data["catigroy"]
#             desc=data["descrition"]
#             time=data["time"]
#             print(f"{num}- {type} | {amount} | {category} | {desc} | {time}")
#             print("====================================")
#      case "4":
#       for item in All_adds:
#             print( item)
#             print("====================================")
#       number=int(input("enter the number of the operation you want to edit: "))
#       data = json.loads(All_adds[number-1])
#       data["Type"]=input("enter the new type(income/expense): ")
#       data["amount"]=input("enter the new amount: ")
#       data["catigroy"]=input("enter the new catigroy: ")
#       data["descrition"]=input("enter the new descrition: ")
#       data["time"]=input("enter the new time: ")
#       final_json = json.dumps(data, indent=4)
#       All_adds[number-1]=final_json
#       for item in All_adds:
#             data = json.loads(item)
#             num=data["id"]
#             type=data["Type"]
#             amount=data["amount"]
#             category=data["catigroy"]
#             desc=data["descrition"]
#             time=data["time"]
#             print(f"{num}- {type} | {amount} | {category} | {desc} | {time}")
#             print("====================================")
#      case "5":
#       for item in All_adds:
#             print( item)
#             print("====================================")
#       number=int(input("enter the number of the operation you want to delete: "))  
#       del All_adds[number-1]   
#       for item in All_adds:
#             data = json.loads(item)
#             num=data["id"]
#             type=data["Type"]
#             amount=data["amount"]
#             category=data["catigroy"]
#             desc=data["descrition"]
#             time=data["time"]
#             print(f"{num}- {type} | {amount} | {category} | {desc} | {time}")
#             print("====================================")
#      case "6":
#           exit =False
#           category=input("enter the catigroy you want to search for: ")
#           for item in All_adds:
#             data = json.loads(item)
#             if category == data["catigroy"]:
#                 exit=True
#                 num=data["id"]
#                 type=data["Type"]
#                 amount=data["amount"]
#                 category=data["catigroy"]
#                 desc=data["descrition"]
#                 time=data["time"]
#                 print(f"{num}- {type} | {amount} | {category} | {desc} | {time}")
#                 print("====================================")
#           if not exit:
#            print("no match")   
            
#      case "7":
#           total_income=0
#           total_expense=0
#           current_balance=0
#           common_categories = []

#           for item in All_adds:
#                 data = json.loads(item)
#                 if data["Type"] == "expense":
#                     total_expense=total_expense+int(data["amount"])
#                 elif data["Type"] == "income":
#                    total_income=total_income+int(data["amount"])
#                 current_balance=total_income-total_expense
#           print(f"total income: {total_income}")    
#           print(f"total expense: {total_expense}")
#           print(f"current balance: {current_balance}")
#           for item in All_adds:
#                 data = json.loads(item)
#                 common_categories.append(data["catigroy"])
#           cate_count =Counter(common_categories) 
#           top_categories ,Count = cate_count.most_common(1)[0]
#           print(f"most common category: {top_categories} | {Count} times") 
#      case "8":
#        filter=input("filter according to :\n1- amount\n2- category\n3- time \n")
#        match filter:
#            case "1":
#             amount=input("enter the amount you want to filter by(income/expense): ")
#             for item in All_adds:
#                 data = json.loads(item)
#                 if amount == data["amount"]:
#                     num=data["id"]
#                     type=data["Type"]
#                     amount=data["amount"]
#                     category=data["catigroy"]
#                     desc=data["descrition"]
#                     time=data["time"]
#                     print(f"{num}- {type} | {amount} | {category} | {desc} | {time}")
#                     print("====================================")
#            case "2":
#                 category=input("enter the category you want to filter by: ")
#                 for item in All_adds:
#                     data = json.loads(item)
#                     if category == data["catigroy"]:
#                         num=data["id"]
#                         type=data["Type"]
#                         amount=data["amount"]
#                         category=data["catigroy"]
#                         desc=data["descrition"]
#                         time=data["time"]
#                         print(f"{num}- {type} | {amount} | {category} | {desc} | {time}")
#                         print("====================================")
#            case "3":
#                 time=input("enter the time you want to filter by(dd/mm/yyyy): ")
#                 for item in All_adds:
#                     data = json.loads(item)
#                     if time == data["time"]:
#                         num=data["id"]
#                         type=data["Type"]
#                         amount=data["amount"]
#                         category=data["catigroy"]
#                         desc=data["descrition"]
#                         time=data["time"]
#                         print(f"{num}- {type} | {amount} | {category} | {desc} | {time}")
#                         print("====================================")

#      case "9":
#       x= False      
#      case _:
#       print("no match") 

# print("program done")
# for item in All_adds:
#             data = json.loads(item)
#             num=data["id"]
#             type=data["Type"]
#             amount=data["amount"]
#             category=data["catigroy"]
#             desc=data["descrition"]
#             time=data["time"]
#             print(f"{num}- {type} | {amount} | {category} | {desc} | {time}")
#             print("====================================")

 #---------------------------------------------------------------------------------------------------------------- 
   


# class cal:
#   def __init__(self ,num1=0,num2=0):
#     self.num1=num1
#     self.num2=num2
#   def mass(fun):
#      def hello(self, *args, **kwargs):
#        print("hello")
#        fun(self, *args, **kwargs)
#        print("bye")
#      return hello
  
#   @mass
#   def add(self):
#         print(self.num1+self.num2)
#   @mass
#   def sub(self):
#       print(self.num1-self.num2)


# ob1=cal(4,5)
# ob1.add()
# ob1.sub()

# def hello(fun):
#     def decrtor(num1,num2):
#         print("hello from 1")
#         fun(num1-7,num2-7)
#     return decrtor

# def heel2(fun):
#    def decrtor(num1,num2):
#             print("hello from 2")
#             fun(num1+2,num2+2)
#    return decrtor
# @heel2    
# @hello
# def add(num1,num2):
#     print(num1+num2)    


# add(4,5)
#===========================================================================
# from typing import List
# def maxLanternBrightness(brightness: List[int]) -> int:
#     total_brightness = 0
#     last_positive_indexs =0
#     y=brightness[0]
#     for index in brightness:
#      total_brightness += index #
#      if total_brightness > y:
#         y=total_brightness #3
#      if total_brightness < 0 :
#         total_brightness = 0
#     return y
       
# arr=[-10, 20, 50, -5]
# print (maxLanternBrightness(arr))

#-------------------------------
# import math
# class Pizza:
#     def __init__ (self  ,raudis):
#        self.raudis=raudis 
#     def cale(self):
#         return Pizza.cal(self.raudis)   
#     @staticmethod
#     def cal(r):
#        return r**2* math.pi

#     # def __str__(self):
#     #     return f"igr {self.ingr}"
# p1 =Pizza(3)
# print(p1.cale())
# print(Pizza.cal(2))
#-------------------------------
# class person:
#     def __init__(self, name , age):
#        self. name=name
#        self.age=age
#     def __str__(self):
#        return f"your name {self.name} and your age is {self.age}"
   
# class women(person):
#     gender="female"

#     def __init__ (self ,name,age,favcolor):
#         super().__init__(name ,age)
#         self.favcolor=favcolor
#     def diplay(self):
#         x=super().__str__() 
#         return x +f"your gender is {self.gender} and your fav color is {self.favcolor}"

    
# p1=person("sam",22)
# w1=women("samera",23,"black")
# print(p1)
# print(w1.diplay())