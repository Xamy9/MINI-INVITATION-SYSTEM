# create an invite function:

def invited(names):
    Numbers_iv = int(input("How many people do you want to invite?: "))
    
    # Iterate through the numbers of invitees:
    for i in range(Numbers_iv):
        Names_iv = input(f"Enter the names of the invitees {i + 1}: ")
        
        names.append(Names_iv)    #Add the names to the empty list of invitees
        
       
        
        # Display the names of the invitees:
        print("This are the names of the invitees") 
        
        # Iterate through the newly added names:
        for name in names: 
           print(f" - {name}")
        
# Create an empty list to store the new names:   
names = []


# Call the funtion and pass the names into it:    
invited(names)        
        

# Verify invitee's names:
while True:
    print("CHECK NAMES OF INVITEES")
    Verify_iv = input("Enter a name: ")
    if Verify_iv not in names:
       print("You are not invited")
    else:
       print("You are invited")
       break    
                    


