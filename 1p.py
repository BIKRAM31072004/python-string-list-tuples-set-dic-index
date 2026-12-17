#Write a program to input a string and print it.
#Write a program to find the length of a string.
# s=input("enter enythink")
# count=0
# print("are writen is :",s)
# print(len(s))
# print(s.upper())
# print(s.lower())
# print(s.capitalize())
# for i in s:
#     if i in "aeiouAEIOU":
#         continue
#     else:    
#         count+=1
# print("count",count)    




#Write a program to count digits in a string.
# s=int(input("enter the age"))
# p=str(int(s))
# print(p,type(p))





#Write a program to check whether a string is empty.
# s=input("enter enythink")
# if len(s)==0:
#     print("empty")
# else:
#     print("not empty")    






#Write a program to check whether a character exists in a string  
# s=input("enter string")
# c=input("enter character")

# if c in s:
#     print("exit string")
# else:
#     print("not exit string")   
  





#Write a program to count how many times a particular character occurs.
# s=input("enter string")
# c=input("enter character")
# count=0

# for i in s:
#     if i in c:
#         count+=1
# print("chacter occurs",count,"time")






#Write a program to find the first occurrence of a character
# s=input("enter stering")
# k=len(s)
# f=k-1
# print(s[f])





#Print the first five characters using slicing.
# s=input("enter string")
# print(s[0: :2])
# print(s[ ::-1])
# print(s[::2])




#extract the middle character of a string:

# s=input("enter the number")
# print(s[0:20])
# n = len(s)
# print(n)
# print(s[n//2])





#Extract the first half of a string.
# s=input("enter anythink")
# p=len(s)//2
# print(s[0:p])






#Extract the second half of a string.
# s=input("enter any think")
# e=len(s)
# p=len(s)//2
# print(s[p:e])







#Reverse only the first half of a string.
# b=input("enter the string")
# s=len(b)//2
# d=b[:s]
# print(d[::-1])





#Reverse only the first half of a string.
# v=input("enter the string")
# e=len(v)
# b=len(v)//2
# d=v[b:e]
# print(d[::-1])





#Reverse only the second half of a string.
# n=input("enter the string")
# v=len(n)
# print(n[1:v])







#Print a string without its last character
# n=input("enter the string")
# v=len(n)-1
# print(n[0:v])

# n=input("enter the string")
# print(n[2:7])







#Check whether a string is a palindrome using slicing.
# s=input("enter sterng")
# b=s[::-1]
# print(s)
# print(b)

# if s==b:
#     print("it is palindrome")

# else:
#     print("it is not palindrome")    







#-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------






#Create a list of five numbers and print it.
# count=0
# list=[]
# s=int(input("how many item add in list"))
# while s>0:
#     a=input("enter item")
#     count+=1
#     list.append(a)
#     s-=1
# print(list,count)    






#Create a list of five names and print it.
# h=int(input("how many student have"))
# count=0
# l=[]
# while h>0:
#     s=input(f"enter {h} no student")
#     l.append(s)
#     h-=1
#     count+=1
# print(l)
# print("total student",count)    






#Find the sum of all elements in a list
# l=[]
# sum=0
# n=int(input("enter no of list"))
# while n>0:
#     s=int(input(f"enter {n}no"))
#     l.append(s)
#     sum+=s
#     n-=1
# print("sum is ",sum)
# print("list is",l)    







#Find the average of list elements.
# e=int(input("no of emplyee"))
# r=e
# l=[]

# sum=0
# while e>0:
#     s=int(input(f"{e} emplyee salary"))
#     l.append(s)
#     sum+=s
#     e-=1
# print(l)
# avg=sum//r
# print("sum is",sum) 
# print("average is ",avg)   



# l=[20,30,40,50,60]
# f=len(l)
# sum=0
# for i in l:
#     sum+=i
# print(sum)  
# avg=sum//f
# print(avg)    









#Count the number of even numbers in a list.
# s=int(input("enter the number"))
# list=[]
# while s>0:
#     i=int(input("enter item"))
#     if (i%2==0):
#         list.append(i)
#     s-=1
# print(list)        
    






#Find the sum of odd numbers
#s=int(input("enter the number"))
# list=[]
# while s>0:
#     i=int(input("enter item"))
#     if (i%2!=0):
#         list.append(i)
#     s-=1
# print(list)   








#Find the product of all elements in a list.
# g=int(input("how many item enter in list"))
# l=[]
# product=1
# while g>0:
#     i=int(input(f"enter {g} no item :" ))
#     product*=i
#     l.append(i)
#     g-=1
# print("product",product)  
# print("list is",l)   









# i=int(input("enter how many item you entry"))
# l=[]
# k=int(input("find the element"))
# while i>0:
#     r=int(input("enter item"))
#     if k==r:
#         print("exit")
#         l.append(r)
    
#     else:
#         print("don't exit")    

#     i-=1

# l=[10,20,30,40,50,60,70]
# k=int(input("enter element are you find"))
# for i in range(len(l)):
#     if l[i]==k:
#         print("position :",i)
#         break

# #
# l=[10,15,20,25,30,35,40]
# l.append(45)
# l.extend([50,55,60])
# l.insert(2,33)
# l.sort()
# l.reverse()
# d=l.copy()
# p=l.copy()
# p.clear()
# d.pop()
# d.remove(20)
# l.count(35)
# print(p)
# print(l)
# print(d)
# print(l.count(35))









#Print the first element of a list.
# li=[10,15,20,25,30,35,40]
# print(li[0:1])
# print(li[-1:])






# #Print the first three elements.
# li=[10,15,20,25,30,35,40]
# print(li[0:3])







#Print the last three elements.
# li=[10,15,20,25,30,35,40]
# print(li[-3:])






#Print elements at even indexes.
# li=[10,15,20,25,30,35,40]
# print(li[::2])






#Print elements at odd indexes
# li=[10,15,20,25,30,35,40]
# print(li[1::2])





#Print elements at odd indexes
# li=[10,15,20,25,30,35,40]
# s=len(li)//2
# print(li[0:s])






#Print the second half of a list.
# li=[10,15,20,25,30,35,40]
# s=len(li)//2
# print(li[s:len(li)])





#Remove the first element using slicing.
# li=[10,15,20,25,30,35,40]
# print(li[1:])






#Remove the last element using slicing.
# li=[10,15,20,25,30,35,40]
# print(li[:-1])






#Replace the first three elements using slicing
# li=[10,15,20,25,30,35,40]
# li[:3]=[100,200,300]
# print(li)






#Combine two lists using slicing
# l1 = [10, 20, 30]
# l2 = [40, 50, 60]

# l1 = l1 + l2

# print(l1)








# #Find all duplicate elements in a list.
# li=[10,20,30,40,30,20,30,10]
# s=[]
# for i in li:
#     if li.count(i)>1 and i not in s:
#         s.append(i)
# print("duplicate" ,s)        







#Remove duplicate elements from a list.  
# li=[10,20,30,40,30,20,30,10]
# s=[]
# for i in li:
#     if i not in s:
#         s.append(i)

# print(s)        

# li=[10,20,30,40,30,20,30,10]
# s=[]
# for i in li:
#     if li.count(i)==1:
#         s.append(i)
# print(s)







#Separate even and odd numbers into two lists.  
# li = [10, 15, 20, 25, 30, 35, 40]

# even = []
# odd = []
# for i in li:
#     if i%2==0:
#         even.append(i)
#     else:
#         odd.append(i) 
# print("even list :",even)
# print("odd list :",odd)           






#Separate positive and negative numbers.
# li=[10,-10,20,-20,30,-30,40,-40]
# positive=[]
# negative=[]
# for i in li:
#     if i>0:
#         positive.append(i)
#     else:
#         negative.append(i)    
# print("positive list :",positive)
# print("negative  list :",negative)        







#Find all numbers greater than 50.
# li=[10,20,30,40,50,60,70,80,90,100]
# grater=[]
# for i in li:
#     if i>50:
#         grater.append(i)

# print("all numbers greater than 50",grater)

# li=[10,20,30,40,50,60,70,80,90,100]
# grater=[]
# for i in li:
#     if i<50:
#         grater.append(i)

# print("all numbers less than 50",grater)







#Find numbers divisible by 5.
# li=[5,15,20,18,26,30,36,45]
# d=[]
# for i in li:
#     if (i%5==0):
#         d.append(i)
# print(d)        







#Find numbers divisible by both 3 and 5.
# li=[5,15,20,18,26,30,36,45]
# d=[]
# for i in li:
#     if (i%5==0 and i%3==0):
#         d.append(i)
# print(d)        






#Count positive, negative, and zero values.
# li=[14,-13,0,-20,-31,65,45,84]
# positive=0
# negative=0
# zero_value=0
# for i in li:
#     if i>0:
#         positive+=1
#     elif i<0:
#         negative+=1
#     else:
#         zero_value+=1

# print("positive :",positive)
# print("negative :",negative)
# print("zero is :",zero_value)







#Find the difference between maximum and minimum values.
# li=[14,-13,0,-20,-31,65,45,84]
# maximum=max(li)
# minimum=min(li)

# difference=maximum-minimum

# print("maximum is " ,maximum)
# print("minimum is" ,minimum)
# print("difference id" ,difference)


# li1 = [10, 20, 30, 40, 50]
# li2 = [30, 40, 60, 70, 80]

# common=[]
# for i in li1:
#     if i in li2:
#         common.append(i)

# print("common element is" ,common)






#Find elements present in the first list but not the second.

# li1 = [10, 20, 30, 40, 50]
# li2 = [30, 40, 60, 70, 80]

# result=[]
# for i in li1:
#     if  i not in li2:
#         result.append(i)

# print(result)     



 
# Merge two lists.
# li1 = [10, 20, 30, 40, 50]
# li2 = [30, 40, 60, 70, 80]
# l3=li1+li2
# print(l3)






#Merge two lists and remove duplicates.
# li1 = [10, 20, 30, 40, 50]
# li2 = [30, 40, 60, 70, 80]

# rerult=[]
# for i in li1+li2:
#     if i not in rerult:
#         rerult.append(i)

# print(rerult)       
# 
# 




# Find the intersection of two lists.  
#  
# li1 = [10, 20, 30, 40, 50]
# li2 = [30, 40, 60, 70, 80]
# intr_section=[]

# for i in li1:
#     if i in li2:
#         intr_section.append(i)

# # print(intr_section)   
# li1 = [10, 20, 30, 40, 50]
# li2 = [30, 40, 60, 70, 80]     
# k=[]
# for i in li1+li2:
#     if i not in k:
#         k.append(i)

# print(k)        


# li1 = [10, 20, 30, 40, 50]
# li2 = [30, 40, 60, 70, 80]

# k = []

# for i in li1 + li2:
#     if i not in k:
#         k.append(i)

# print("Union:", k)


# #
# li = [10, 20, 30, 40, 50]

# li = li[-1:] + li[:-1]

# print(li)







#Rotate a list one position to the left.
# li = [10, 20, 30, 40, 50]

# li=li[1:]+li[:1]
# print(li)







#Find the frequency of every element in a list.  
# li = [10, 20, 10, 30, 20, 10, 40]
# for i in li:
#     print(i,"=",li.count(i))






#Check whether a list is a palindrome.
# li=[10,20,30,40,50,40,30,20,10,]

# if li==li[ ::-1]:
#     print("list is a palindrome.")
# else:
#     print("list is not a palindrome.")
# 
 
# li=[10,20,30,40,50,40,30,20,10]
# h=li.copy()
# #print(h)
# li.reverse()
# #print(li)
# if li==h:
#     print("it is a palindrome")
# else:
#     print("it is not a palindrome")    





#Create a set containing five numbers.

# # t=(12,45,75,48,47,20)
# # print(t,type(t),len(t))





# #Print the first element of a tuple.
# t=(12,45,75,48,47,20,12)
# print(t[:1])
# print(t[0])
# l=len(t)-1
# print(t[l])
# print(t[-1]) #Print the last element using negative indexing.
# print(t[:3])  #Print the first three elements using slicing.
# print(t[::-1])
# print(t.count(12))
# print(t.index(47))




# #Check whether an element exists in a tuple
# t=(12,45,75,48,47,20,12)
# f=int(input("enter no are you find"))
# if f in t:
#     print("exit")
# else:
#     print("not exit")    


# #Find the maximum value in a tuple.
# t=(12,45,75,48,47,20,12)
# p=max(t)
# print(p)

# r=sorted(t)
# #print(r)
# print(r[-1:]) 






# # Find the minimum value in a tuple.
# t=(12,45,75,48,47,20,12)
# d=min(t)
# print(d)


#Find the minimum value in a tuple

# t=(12,45,75,48,47,20,12)
# sums=0
# for i in t:
#     sums+=i
# print(sums)
# d=sum(t)
# print(d)

#Convert a list into a tuple.
# li=[45,45,58,64,35,45]
# print(li,type(li))
# f=tuple(li)
# print(f,type(f))






#Convert a tuple into a list.
# li=(45,45,58,64,35,45)
# print(li,type(li))
# k=list(li)
# print(k,type(k))





#Remove duplicate values from a tuple.
# li=(45,45,58,64,35,45)
# h=()
# for i in li:
#     if i not in h:
#         h=h+(i,)
# print(h)  
# g=tuple(set(h))
# print(g)







# li=[10,20,30,40,50,40,30,20,10,]
# h=list(set(li))
# h.sort()
# print(h)






#Create a set containing five numbers.
# s={1,2,3,4,5,6,7,8,9}
# print(s,type(s))


# s={1,2,3,4,5,6,7,8,9}
# h=int(input("how many element enter in set"))
# while h>0:
#     i=int(input("enter element"))
#     s.add(i)
#     h-=1
# print(s)    



#Add multiple elements
# s={1,2,3,4,5,6}
# s.update({78,54,65,64})
# print(s)

#Remove an element from a set.
# s={1,2,3,4,5,6,7}
# print(s)
# s.remove(5)
#s.remove(10)    # error if 10 doesn't exist
# print(s)

#Safely remove an element using discard().
# a={1,2,3,4,5,6,7}
# print(a)
# a.discard(10)   # no error

# print(a)



#Check whether an element exists in a set.
# s={1,2,3,4,5,6,7,8}
# i=int(input("enter no"))

# if i in s:
#     print("no is exit")

# else:
#     print("no doesn't exit")    




#Find the union of two sets.
# a={1,3,5,7,9}
# b={2,4,6,8,0}
# s=a.union(b)
# c=a|b
# print(s)
# print(c)




#Find the intersection of two sets.
# a={1,3,5,7,9,6,8}
# b={2,4,6,8,0,1,3}
# d=a.intersection(b)
# print(d)
# print(a & b)


#Find the difference between two sets.

# a={1,3,5,7,9,6,8}
# b={2,4,6,8,0,1,3}
# print(a.difference(b))
# print(a-b)


#Find the symmetric difference between two sets.

# a={1,3,5,7,9,6,8}
# b={2,4,6,8,0,1,3}
# print(a.symmetric_difference(b))
# print(a^b)


#Check whether one set is a subset of another.
# a={1,2}
# b={1,2,3,4}
# s=a.issubset(b)
# print(s)


#Check whether one set is a superset of another.
# a={1,2,3,4,5}
# b={1,2}
# s=a.issuperset(b)
# print(s)



#Find common elements between three sets.
# a={1,2,3,4,5,6}
# b={3,4,5,6,7,8}
# c={4,5,6}
# d=a.intersection(b.intersection(c))
# e=a.intersection(b,c)
# print(d)




#Remove duplicate values from a list using a set.
# a={1,2,3,4,5,6,1,3,4,6}
# d=list(set(a))
# print(d)


#Find duplicate characters in a string using sets. it is common code

# s="good morning bikram swain"
# a=set(s)
# for i in a:
#     if s.count(i)>1:
#         print(i)



#Find numbers present in both lists using sets.
# li1=[10,20,36,54,98,32,45]
# li2=[54,68,98,65,36,36,54]
# li3=set(li1).intersection(set(li2))
# print(li3)



#Find numbers present in only one of two lists.
# li1 = [10, 20, 30, 40]
# li2 = [30, 40, 50, 60]

# a = set(li1)
# b = set(li2)

# result = a.symmetric_difference(b)

# print(result)

#Find the number of unique elements in a list







#Create a dictionary containing student information.

# student={
#     "name":"bikram",
#     "age":22,
#     "sec":"B",
#     "course":"B-tech"
# }


#Print all key-value pairs.  
# print(student.keys())
# print(student.values())
# for key,value in student.items():
#     print(key,value)
   





# student={
#     "name":"bikram",
#     "age":22,
#     "sec":"B",
#     "course":"B-tech"
# }
# student.update({"course" : "CSE"})             #Add a new key-value pair.
# student.update({"sec" : "c"})                  #Update an existing value.
# student.pop("course")

# for key,value in student.items():              #Print all key-value pairs.
#     print(key,value)





# student={
#     "name":"bikram",
#     "age":22,
#     "sec":"B",
#     "course":"B-tech"
# }
# found =False
# s=input("enter key")
# for i in student.keys():
#     if i==s:
#         found=True
#         break
# if found:
#      print("exit")
                  
# else:
#         print("don't exti")
        

# STUDENT={
#      "NAME":"BIKRAM",
#      "AGE":"22",
#      "ADDRESS":"JS PUR",
#      "COLLEGE NAME":"RAAJDHANI ENGINEERING COLLEGE"
# }
# S=STUDENT.copy()
# print(S)




# STUDENT={
#      "NAME":"BIKRAM",
#      "AGE":"22",
#      "ADDRESS":"JS PUR",
#      "COLLEGE NAME":"RAAJDHANI ENGINEERING COLLEGE"
# }





# student1={
#     "name":"bikram",
#     "age":22,
#     "sec":"B",
#     "course":"B-tech"
# }





# m=student1.copy()
# m.update(STUDENT)
# print(m)







