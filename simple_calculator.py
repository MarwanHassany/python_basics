more = True
while more == True:
    print("What is the Equation")
    num1 = 2
    num2 = 2
    symbol = "+"
    equation = input(str(num1) + " " + symbol + " " + str(num2))
    def calculation():
        result = 0
        if symbol == '*':
            result = num1 * num2
        elif symbol == '/':
            result = num1 / num2
        elif symbol == '-':
            result = num1 - num2
        elif symbol == '+':
            result = num1 + num2
        return result
    result = calculation()
    print("The result = " + str(result))
    Ans = input("More? yes or no\n")
    if Ans == "yes" or Ans == "Yes":
        more = True
    elif Ans == "no" or Ans == "No":
        more = False
        print("Goodbye")