s=str
strs=""
for i in s:
    if i not in strs:
        strs+=i
if len(strs)%2!=0:
    print("IGNORE HIM!")
else:
    print("CHAT WITH HER!")

