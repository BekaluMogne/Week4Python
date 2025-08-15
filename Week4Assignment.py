
#Example.txt has  text Bekalu Mogne
data_to_save = " Are you learning PLP software Develeopment?" # this text to be modified
file_name = "Modified.txt"
with open("Example.txt", "r") as file:# I am openning Example.txt to read  
    data = file.read()
    with open('Modified.txt','w') as file:  # open the modified text to write
        file.write(data) # write the previous data to the new file 
        file.write(data_to_save)
with open('Modified.txt','r') as file:  
        updated=file.read()
print(updated)#print the updated text of the new modified.txt file
