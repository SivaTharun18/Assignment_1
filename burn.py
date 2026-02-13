def countvowcon(s):
    vc=0
    cc=0
    vowels="aeiouAEIOU"
    for ch in s:
        if ch in vowels:
            vc+=1
        else:
            cc+=1
    print("number of vowels is",vc)
    print("number of consonants is",cc)

s=input("enter a string")
countvowcon(s)
