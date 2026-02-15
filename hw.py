s="Shruti Lawate"
#a) 5 positive + positive index slicing
print(s[0:6])  #Shruti
print(s[7:14]) #Lawate
print(s[ :14:2]) #Sru aae
print(s[1:14:2]) #htiLwt
print(s[0:14:3]) #Sutaa
print(s[ : : ])  #full string(Shruti Lawate)

# b) 5 negative + negative index slicing
print(s[-1:-7:-1])  #etawaL
print(s[-1:-14:-1]) #etawaL iturhS
print(s[ : : 2])  #Srt aae
print(s[-1:-14:-3]) #eaaS
print(s[ : : -1])  #full string in reverse(etawaL iturhS)

#C) 5 positive + negative index slicing
print(s[0:-7])  #Shruti
print(s[7:-1]) #Lawate
print(s[ : :-2]) #Sru aae
print(s[1:-1:2]) #htiLwt
print(s[0:-1:3]) #Sutaa

#d) 5 negative + positive index slicing
print(s[-1:6])  #empty
print(s[-14:6]) #Shruti
print(s[-14:12:2]) #Srt aa
print(s[-14:13:1]) #Shruti Lawate
print(s[-14:9]) #Shruti La

#e)5 on positive step value->1,2,3,4,5
print(s[ : : 1])  #full string(Shruti Lawate)
print(s[2:9:2])  #rt a
print(s[ : : 3])  #Sutaa
print(s[1:14:4]) #hLw
print(s[0:14:5]) #Saa

#f)5 on negative step value->-1,-2,-3,-4,-5
print(s[ : : -1])  #full string in reverse(etawaL iturhS)
print(s[-3:-14:-2])  #aa trS
print(s[-5:-12:-3]) #air
print(s[-1:-14:-4]) #eatS
print(s[ :-10:-5])  #eL