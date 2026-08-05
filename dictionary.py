eng2sp = {}                  

eng2sp['one']   = 'uno'   
eng2sp['two']   = 'dos' 
eng2sp['three'] = 'tres'
print(eng2sp)


eng2sp1 = { 
   'one' :  'uno',
   'two' : 'dos',
   'three' : 'tres',
}
print(eng2sp1)
print(eng2sp1['one'])

num_len = len(eng2sp)
print(num_len)
del eng2sp['three']
print(eng2sp)
num_len = len(eng2sp)
print(num_len)

#eng2sp['one'] = 'one' +' dos'
#print(eng2sp)
eng2sp['one'] = eng2sp['one'] +' dos'
print(eng2sp)

print(list(eng2sp.keys()))


print(list(eng2sp.values()))


print(list(eng2sp.items()))

for k in eng2sp.keys():     # the order in which we get the keys is not defined
 print("Got the key as", k, "which maps to the value of", eng2sp[k])

for v in eng2sp.value():     # the order in which we get the keys is not defined
 print("Got the key as",v, "which maps to the value of", eng2sp[v])


for i in eng2sp.items():     # the order in which we get the keys is not defined
 print("Got the key as", i, "which maps to the value of", eng2sp[i])

