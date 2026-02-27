# build from scratch
# 1. word frequency counter
# 2. find duplicate in a list
# 3. implement your own simple hashmap class
    
#     focus:
#     dictionnary internally
#     collision
#     time complexity thinking

#===========================================================================================================
#world frequency counter
words = [
    "apple", "apple", "apple", "apple",        # 4
    "banana", "banana", "banana",              # 3
    "orange", "orange", "orange",              # 3
    "grape", "grape",                          # 2
    "mango", "mango",                          # 2
    "peach",                                   # 1
    "cherry", "cherry",                        # 2
    "kiwi",                                    # 1
    "melon", "melon", "melon",                 # 3
    "pear",                                    # 1
    "plum",                                    # 1
    "berry", "berry",                          # 2
    "lemon",                                   # 1
    "lime",                                    # 1
    "papaya"                                   # 1
]
tally_dict={}
for word in words:
    #i want to use dictionary
    if word in tally_dict:
        tally_dict[word]+=1 #increment value ditambah 1
    if word not in tally_dict:
        #i want to insert the new key
        tally_dict[word]=1 #iniiate new key yang masuk di hitung 1
print("hasil anjel:",tally_dict)    
                                
#versi library
from collections import Counter
x=Counter(words)
print("hasil library",x)
#===========================================================================================================

#find duplicate in a list
#with the same list
#manually we still doing the dictionary thing.

# for word in words:            #this one wrong, this looping the list
#     if tally_dict[word]==1:
#         print(word," is unique")
#     if tally_dict[word]>1:
#         print(word," is a duplicate")

for key in tally_dict:          #this one correct, looping the key in the dictionary
    if tally_dict[key]>1:
        print(key," is a duplicate")

#===========================================================================================================

# 3. implement your own simple hashmap class
#basically making dictionary from scratch.

class Person:
    def __init__(self):
        self.buckets=[None]*10

    def __hash__(self,key):
        return len(str(key))%10
    
    def put(self,key,value):
        

# person_dict={
#     "name":"gary",
#     "age":20,
#     "grade":"8th"
# }
# print(person_dict["name"])