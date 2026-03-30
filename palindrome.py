s = input("Enter a string ")
flag = 1
for i in range(len(s)//2):
        if(s[i] != s[len(s)-i-1] ):
            flag =0
            break
if flag ==1:
    print("Palindrome")
else:
     print("Not palindrome")



#using reverse method
s = input("Enter a string ")
rev = s[::-1]
if s== rev:
    print("Palindrome")
else:
     print("Not palindrome")
