#SALMA ALI ABDALLAH
#EASTC/BDTS/25/02936

#1(a)
print(f'He said,"John\'s program is easy to read"')

#1(b)
num = input("Enter an integer: ")
reversed_num = num[::-1]
print(f"The reversed number is: {reversed_num}")

#2
str = 'mwakanemeLE Jacqueline mmbaga 2021-06-56789 f'

# (a) Display the value of str

print(f"{str}")

# Extract components without using split()
space1 = str.find(' ')
space2 = str.find(' ', space1 + 1)
space3 = str.find(' ', space2 + 1)
space4 = str.find(' ', space3 + 1)

firstname = str[:space1]
middlename = str[space1+1:space2]
surname = str[space2+1:space3]
regno = str[space3+1:space4]
sex = str[space4+1:].strip()

# (b) Display particulars with capitalization
print(f"Firstname: {firstname.capitalize()}")
print(f"Middle name: {middlename.capitalize()}")
print(f"Surname: {surname.upper()}")
print(f"Reg. No.: {regno}")
print(f"Sex: {sex.upper()}")

# (c) Display fullname as: SURNAME, F.M.
print(f"Fullname is: {surname.upper()}, {firstname[0].upper()}.{middlename[0].upper()}.")

# (d) Display True/False for Male/Female using boolean expressions
print(f"Is student Male?...... {sex.upper() == 'M'} # True/False")
print(f"Is student Female?... {sex.upper() == 'F'} # True/False")