s="umar"
s = list(s)
if s[0].isupper():
    print("".join(s))
else:
    s[0]=s[0].upper()
    print("".join(s))
