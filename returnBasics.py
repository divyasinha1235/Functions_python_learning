#Return concept using

# PRACTICE QUESTIONS
""" 1. Write a function square(num) that returns the square of a number."""

def square_fuc(num):
    return num **2

result = square_fuc(25)
print("Square of a number is : ", result)


""" 2. Write a function that takes a string and returns the count of vowels and
consonants separately. """
# str1 = input("ENter the string user wants to write: ")

def vowel_count(str1):
    vowel1 ="aeiouAEIOU"
    
    countVowel = 0 
    countConstants = 0
    
    for eachChar in str1:
        if(eachChar.isalpha()):
            if(eachChar in vowel1):
                countVowel = countVowel+1
            else:
                countConstants = countConstants + 1
                
    return countVowel, countConstants

vowel, constants =  vowel_count("Divya Sinha")
print(vowel, constants)


""" 3. Define a function convert_to_upper(word) that returns the uppercase
version of the string. """

def convert_to_upper(word):
    return word.upper()

result1 = convert_to_upper("divya")
print(result1)



""" 4. Create a function full_name(fname, lname) that returns the full name
joined with a space. """

def full_name(fname, lname):
    return fname+" "+lname

fullName = full_name("Divya","Sinha")
print(fullName)




""" 5. Define a function message(text="Keep Learning!") and call it with and
without an argument. """
def message(text="Keep Learning!"):
    print(text)
    
message()
message("Good Evening!")


""" 6. Create a function login(username, password="1234") that prints the
credentials. """

def login(username, password="1234"):
    print("Username is : ",username)
    print("Password is : ",password)
    
login("dsinha123@gmail.com")



""" 7. Write a program with a local variable score inside a function and a global
one outside. """
score = 90
def marks(score1):
    return score1
    
result2 = marks(88)
print("Local Score: ",result2)

print("Global Score: ",score)


""" 8. Create a program using global keyword to modify a variable from inside
a function. """

globalKey = 100

def modifyKey():
     global globalKey
     globalKey = 66
     print("Changing Global Key 100 to 66 from the Local Key i.e. inside the function: ", globalKey)
     
modifyKey()



""" Practice Set 8 (Consolidated)


1. Write a function to calculate the factorial of a number.
2. Write a recursive function to print numbers from 1 to N.
3. Write a function that checks if a number is prime.
4. Write a recursive function to find the sum of first N natural numbers.
5. Write a function greet_user(name) that prints a personalized message for
Saumya Singh.
6. Write a recursive program to print the reverse of a string.
7. Write a function to return the largest of 3 numbers.
8. Write a recursive function to print even numbers from 2 to N.
9. Write a function that returns both the sum and average of 5 inputs.
10.Write a program to count vowels in a string using a function. """


    
    
