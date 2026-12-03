#create the function
def list_of_tuples():

    #create an empty list
    result=[]

    #ask for the number of movies, so that the program 
    # knows how many times to repeat the cycle
    n=int(input("Number of films: "))

    #create a cycle
    for i in range(n):
        string=input("Movie title: ")
        number=float(input("Raiting: "))

        #create a tuple with elements
        result.append((string, number))

    #sort, the value with 0 index is the title of the movie,
    # the value with 1 index is the rating
    result.sort(key=lambda x: x[1])

    return result

#output the result
print(list_of_tuples())  
