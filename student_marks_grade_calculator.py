English=int(input("Enter English Marks:"))
Math=int(input("Enter Math Marks:"))
Science=int(input("Enter Science Marks:"))
Hindi=int(input("Enter Hindi Marks:"))
Computer=int(input("Enter Computer Marks:"))
Total= English + Math + Science + Hindi + Computer
Percentage=(Total/500)*100
if(Percentage>=90):
  Grade ="A+"
elif(Percentage>=80 and Percentage<90):
  Grade ="A"
elif(Percentage>=70 and Percentage<80):
  Grade ="B"
elif(Percentage>=60 and Percentage<70):
  Grade ="C"
elif(Percentage>=50 and Percentage<60):
  Grade ="D"
else:
  Grade ="F"
print("-----------RESULT-----------")
print()
print("English=",English)
print("Math=",Math)
print("Science=",Science)
print("Hindi=",Hindi)
print("Computer=",Computer)
print()
print("Total Marks=",Total)
print("Percentage=",Percentage,"%")
print("Grade=",Grade)
print()
print("------Thank You----------")