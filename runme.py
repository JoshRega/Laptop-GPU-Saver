
import json
import os
def addTasks(data):
    da_list = []
    count = 0
    daInput = ""
    while(daInput != "STOP"):
        daInput = input("Add EXACT run name or STOP: ")
        if daInput == "STOP":
            combined = data+da_list
            for x in combined:
                print(x)
            if(len(da_list) > 0):
                with open('var.json','w')as f:
                    json.dump((combined),f)
            
        else:
            count+=1
            da_list.append(daInput)
    

def checkJson():
    with open('var.json','r')as f:
      data = json.load(f)
      if not data:
          print("Nothing yet, please add tasks through the 'A' command")
          return []
    
      else:
          return data

def clearJson():
    with open('var.json','w')as f:
        json.dump([],f)
def killTasks(data):
    if not data:
        print("nothing to kill!")
    else:
        for task in data:
            print(f"Killing: {task}")
            os.system(f'taskkill /F /IM "{task}"')
def printJson():
    with open('var.json','r')as f:
      data = json.load(f)
      if not data:
          print("Nothing yet, please add tasks through the 'Add' command")
      else:
          for x in data:
              print(x)

command ='' 
while(command != "Exit"):
    print("Enter Commmand : 'Add','Run','Delete'")
    command = input('')
    data= checkJson()
    if(command == "Add"):
        addTasks(data)
        
    elif(command == "Delete"):
        clearJson()
    elif(command =="Run"):
        print("Stopping programs...")
        killTasks(data)
    elif(command =="Print"):
        printJson()
    else:
        print("invalid command! Please try again")
    
   
