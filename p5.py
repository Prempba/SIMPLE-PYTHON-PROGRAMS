a=10                          #inserting 'a' value
b=20                          #inserting 'b' value
print("before swap:",a,b)     #printing value before swapping

#swap operation

temp=a                        #take temp as an temporary variable
a=b                           #assign 'a'  as  'b'
b=temp                        #assign 'b' as 'temp'

print("after swapping:",a,b)  #printing value after swapping

a=10                          #inserting 'a' value
b=20                          #inserting 'b' value
print("before swap:",a,b)     #printing value before swapping

a,b=b,a


print("after swapping:",a,b)  #printing value after swapping
