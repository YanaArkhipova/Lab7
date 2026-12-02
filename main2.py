sequence=list(map(int, input("Enter the sequence of numbers: ").split()))
number=int(input("Enter the number: "))
def check_number(sequence, number):
    if number in sequence:
        return True
    else:
        return False
print(check_number(sequence, number))
