import json
from collections import Counter
All_adds=[]
x=True
try:
    with open("All_adds.json", "r") as f:
        All_adds = json.load(f)
except FileNotFoundError:
    pass

while x :
    print ("""===== expense management system=====
1- Add income
2- Add expense
3- view all
4- edit operation
5- delete operation
6- search
7- statistics
8- filter
9- exit

""")
    operation= input("enter the number of the operation: ")
    
    match operation:
     case "1":
      fixed_keys = [ "amount", "catigroy", "descrition", "time"]

      income_data = {"Type": "income" ,"id":All_adds.__len__() + 1}
      print("--- Please fill in the details --- \n")
      for key in fixed_keys:
        value = input(f"Enter value for '{key}': ")
        income_data[key] = value
      
      final_json = json.dumps(income_data, indent=4)
      All_adds.append(final_json)
      print("\n--- result---")
      print(final_json)
     case "2":
        expense_data = {"Type": "expense" ,"id":All_adds.__len__() + 1}
        print("--- Please fill in the details --- \n")
        for key in fixed_keys:
            value = input(f"Enter value for '{key}': ")
            expense_data[key] = value
        final_json = json.dumps(expense_data, indent=4)
        All_adds.append(final_json)
        print("\n--- result---")
        print(final_json)
     case "3":
        for item in All_adds:
            data = json.loads(item)
            num=data["id"]
            type=data["Type"]
            amount=data["amount"]
            category=data["catigroy"]
            desc=data["descrition"]
            time=data["time"]
            print(f"{num}- {type} | {amount} | {category} | {desc} | {time}")
            print("====================================")
     case "4":
      for item in All_adds:
            print( item)
            print("====================================")
      number=int(input("enter the number of the operation you want to edit: "))
      data = json.loads(All_adds[number-1])
      data["Type"]=input("enter the new type(income/expense): ")
      data["amount"]=input("enter the new amount: ")
      data["catigroy"]=input("enter the new catigroy: ")
      data["descrition"]=input("enter the new descrition: ")
      data["time"]=input("enter the new time: ")
      final_json = json.dumps(data, indent=4)
      All_adds[number-1]=final_json
      for item in All_adds:
            data = json.loads(item)
            num=data["id"]
            type=data["Type"]
            amount=data["amount"]
            category=data["catigroy"]
            desc=data["descrition"]
            time=data["time"]
            print(f"{num}- {type} | {amount} | {category} | {desc} | {time}")
            print("====================================")
     case "5":
      for item in All_adds:
            print( item)
            print("====================================")
      number=int(input("enter the number of the operation you want to delete: "))  
      del All_adds[number-1]   
      for item in All_adds:
            data = json.loads(item)
            num=data["id"]
            type=data["Type"]
            amount=data["amount"]
            category=data["catigroy"]
            desc=data["descrition"]
            time=data["time"]
            print(f"{num}- {type} | {amount} | {category} | {desc} | {time}")
            print("====================================")
     case "6":
          exit =False
          category=input("enter the catigroy you want to search for: ")
          for item in All_adds:
            data = json.loads(item)
            if category == data["catigroy"]:
                exit=True
                num=data["id"]
                type=data["Type"]
                amount=data["amount"]
                category=data["catigroy"]
                desc=data["descrition"]
                time=data["time"]
                print(f"{num}- {type} | {amount} | {category} | {desc} | {time}")
                print("====================================")
          if not exit:
           print("no match")   
            
     case "7":
          total_income=0
          total_expense=0
          current_balance=0
          common_categories = []

          for item in All_adds:
                data = json.loads(item)
                if data["Type"] == "expense":
                    total_expense=total_expense+int(data["amount"])
                elif data["Type"] == "income":
                   total_income=total_income+int(data["amount"])
                current_balance=total_income-total_expense
          print(f"total income: {total_income}")    
          print(f"total expense: {total_expense}")
          print(f"current balance: {current_balance}")
          for item in All_adds:
                data = json.loads(item)
                common_categories.append(data["catigroy"])
          cate_count =Counter(common_categories) 
          top_categories ,Count = cate_count.most_common(1)[0]
          print(f"most common category: {top_categories} | {Count} times") 
     case "8":
       filter=input("filter according to :\n1- amount\n2- category\n3- time \n")
       match filter:
           case "1":
            amount=input("enter the amount you want to filter by(income/expense): ")
            for item in All_adds:
                data = json.loads(item)
                if amount == data["amount"]:
                    num=data["id"]
                    type=data["Type"]
                    amount=data["amount"]
                    category=data["catigroy"]
                    desc=data["descrition"]
                    time=data["time"]
                    print(f"{num}- {type} | {amount} | {category} | {desc} | {time}")
                    print("====================================")
           case "2":
                category=input("enter the category you want to filter by: ")
                for item in All_adds:
                    data = json.loads(item)
                    if category == data["catigroy"]:
                        num=data["id"]
                        type=data["Type"]
                        amount=data["amount"]
                        category=data["catigroy"]
                        desc=data["descrition"]
                        time=data["time"]
                        print(f"{num}- {type} | {amount} | {category} | {desc} | {time}")
                        print("====================================")
           case "3":
                time=input("enter the time you want to filter by(dd/mm/yyyy): ")
                for item in All_adds:
                    data = json.loads(item)
                    if time == data["time"]:
                        num=data["id"]
                        type=data["Type"]
                        amount=data["amount"]
                        category=data["catigroy"]
                        desc=data["descrition"]
                        time=data["time"]
                        print(f"{num}- {type} | {amount} | {category} | {desc} | {time}")
                        print("====================================")

     case "9":
      x= False      
     case _:
      print("no match") 

print("program done")
for item in All_adds:
            data = json.loads(item)
            num=data["id"]
            type=data["Type"]
            amount=data["amount"]
            category=data["catigroy"]
            desc=data["descrition"]
            time=data["time"]
            print(f"{num}- {type} | {amount} | {category} | {desc} | {time}")
            print("====================================")