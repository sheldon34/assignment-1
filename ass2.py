my_List=[]
my_List.append(10)
my_List.append(20)
my_List.append(30)
my_List.append(40)


my_List.insert(1,15)

my_List.extend([50,60,70])
my_List.pop()
my_List.sort()

index_of_30 = my_List.index(30)
print("List:", my_List)
print("Index of 30:", index_of_30)