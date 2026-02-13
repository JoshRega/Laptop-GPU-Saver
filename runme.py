
import json
import os
def addTasks(data):
    da_list = []
    count = 0
    daInput = ""
    while(daInput.lower() != "stop"):
        daInput = input("Add EXACT run name or STOP: ")
        if daInput.lower() == "stop":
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
    if not os.path.exists('var.json'):
        with open('var.json','w') as f:
            json.dump([],f)
    with open('var.json','r')as f:
      data = json.load(f)
      if not data:
         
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
          print("Processes to kill: ")
          for x in data:
              print(x)

command ='' 
while(command.lower() != "exit"):
    print("Enter Commmand : 'Add','Run','Clear','Print','Exit'")
    command = input('').lower()
    data= checkJson()
    if(command == "add"):
        addTasks(data)
        
    elif(command == "clear"):
        clearJson()
    elif(command =="run"):
        print("Stopping programs...")
        killTasks(data)
    elif(command =="print"):
        printJson()
    elif(command.lower()=='exit'):
        break
    else:
        print("invalid command! Please try again")
    
   
