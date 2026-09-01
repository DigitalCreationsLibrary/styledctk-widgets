
dict1 = {"a":1,"b":2,"c":3}
dict2 ={"c":4,"d":5,"e":6}
this_list= [dict1,dict2]
v1 =  this_list[0]
v2 = this_list[1]

v1.update({"c":10})
v2.update({"f":7})

print(this_list )
