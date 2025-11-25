#hospital.py
patients=[]
def manage_patient(action):
   if action=='add':
      patients.append({
         'ID':input("enter patient ID:"),
         'Name':input("enter patient name:"),
         'Age':input("enter patient age:"),
         'disease':input("enter patient disease:"),
      })
      print("\nPatient added successfully!\n")
   elif action=='display':
         print("\n---List of patients---")
         if not patients:
                print("no patients in the system.\n")
              else:
          for p in patients:
                    print(f"ID:{P['ID']},
                 else:
                   
                  
                        
