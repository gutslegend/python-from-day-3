'''
numeri datatypes -- int , float, complex
boolean -- true / false

#boolean-- validation and checking case
password = True

#int, float, bool, complex can perform arithemetic  operations
#print (2+3)
print (True*45)
print(false*0+35)
#Follow bodmas -- brackets, division,multiplication,addition,substraction
'''
#sequence type -- lists, strings , tupples , sets , frozensets, mapping (dict)
#seqence is a collection of ibjects (same/different)
#lists -- a list is mutable,ordered,index,heterogenous,sequence
subjects = ['python',1.5,'Aptitude']
print(subjects)
print (type(subjects))
print(len(subjects)) # len()which returns the no.of items in a collection
print(subjects[0])#indexing starts at 0 and ends at len(obj)-1
#Mutable -- we can modify the elements in the collection
subjects[0] = "FastAPI"
print (subjects)

#typecasting for above lists -- int,float,complex,bool
#a = int (subjects)
#print(a)
#b = float(subjects)
#c = complex(subjects)
'''
d = bool (subjects)
print(d)
e = bool([])
print(e)

#strings -- sequence of unicode characters, where we use single,double
#stringa are indexed, ordered,immutable sequence
name='akhil'
place='vizag'
print(type(name))
print(len(name))
print(name[2])
#str-- int , bool, float,list
print(int('123')) #converstion of numeric string
c='12.45.'
d = float(c)
#print (d)
print(type(d))
e = [1,2,3,]
f = str(e)
print(f)
print(len(f)) #every char is mapping into index
'''
#tupple -- it is an indexed.ordered,immutable sequence, we use parenthesis
#to denote the data...(coordinates,directions)
data  = (1,2.5,'codegnan')
print(data)
print(type(data))
print(len(data))
print(data[3])
#data[1] = 'akhil' it raises typeError

#convert to int,float,bool,str,list





























