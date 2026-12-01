a=int(input("enter the mark of physics"))
b=int(input("enter the mark of chemistry"))
c=int(input("enter the mark of biology"))
totalmark=a+b+c
Average=totalmark/3
print("Average=",Average)
if Average>=80:
	print("Grade A")
elif Average <=80 and Average>60:
	print("Grade B")
else:
	print("Grade C")
