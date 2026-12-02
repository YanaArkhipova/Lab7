string=input("Enter the string: ")
number=int(input("Enter the number: "))
def code(string, number):
    result=""
    for i in range(number):
        result=result+string
    return result
print(code(string,number))
