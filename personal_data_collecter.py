print("Welcome To Interactive Personal Data Collector!")

name = str(input("Kindly Enter Your Name: "))
age = int(input("Kindly Enter Your Age: "))
height = float(input("Kindly Enter your Height In 'Meters':  "))
favourite_number = int(input("Kindly Enter Your Favourite Number:  "))
print()
print("THANK YOU! We've collected some data, Here is the data: ")
print()

birth_year = 2026 - age
print("Your Name: ", name)
print("Your Age: ", age)
print("Your Height is : ", height)
print("Your Favourite number: ", favourite_number)
print()
print(f"Your birth year is approximately :  {birth_year} (Based on your age of {age})")
print()
print("Thank you for using The Personal Data Collecter, Goodbye!")

