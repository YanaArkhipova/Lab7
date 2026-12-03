first_s=input("The first sequence: ").split()
second_s=input("The second sequence: ").split()
def combination(first_s, second_s):
    result=[]
    for i in range(len(first_s)):
        result.append(first_s[i])
        result.append(second_s[i])
    return " ".join(result)
print(combination(first_s, second_s))
