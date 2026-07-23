#POP Element
a = {2,4,6,8}
a.pop()
print(a)

#REMOVE Element
a={1,3,5,7,9}
a.remove(3)
print(a)

#UPDATE Element
a={10,12,14,16,18,20}
old_element=12
new_element=13
a.remove (old_element)
a.add(new_element)
print(a)

ep1={
    122:45,
    123:89,
    567:69,
    670:69
}
ep2={
    222:67,
    566:90
}

ep1.update(ep2)
# ep1.clear()
print(ep1)
