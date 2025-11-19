phone_number=input("Enter your phone number:")
if phone_number.startswith('+977'):
    print("Valid Nepal Number")
else:
    print("Invalid Nepal Number")
replace=phone_number.replace('-','').replace(' ','').replace(',','')    
print(replace)