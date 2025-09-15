'''
🔹 Mini Project (End of Day 1)
👉 Temperature Converter App (console version)
Ask the user if they want to convert Celsius to Fahrenheit or Fahrenheit to Celsius.
Based on choice, do the correct calculation.
'''
def menu ():
    print("WILCOME TO COVERT TEMPERTURE CALCULATION")
    print("1. Choise the option to convert Celsius to Fahrenheit")
    print("2. Choise the option to convert Fahrenheit to Celsius")
    print("3. CLOSE")

    while True:
        choise=input("Choise 1-3 option: ")
        if choise=='1':
            # Celsius to Fahrenheit
            celsius = float(input("Enter temperature in Celsius: "))

            fahrenheit = (celsius * 9/5) + 32

            print("Temperature in Fahrenheit:", fahrenheit)
            
        elif choise=='2':
            #Fahrenheit to Celsius

            Fahrenheit=float(input("Enter temperature in Fahrenheit: "))

            celsius=((-32+Fahrenheit))*5/9

            print("Temperature in Celsius:",celsius)

            print(f"Temperature in Celsius {celsius}")
        elif choise=='3':
            print("Good bye, see you soon")
            break
        else:
        
            print("INVALID OPTION")
menu()                