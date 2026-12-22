s1=input("Enter the first String:")
s2=input("Enter the second String:")

if len(s1)!=len(s2):
    print("Not Isomorphic")
else:

    d1={}
    d2={}

    for i in range(len(s1)):
        if s1[i]  in d1 and d1[s1[i]]!=s2[i]: 
            print("Not Isomorphic")
            break
        if s2[i] in d2 and d2[s2[i]]!=s1[i]:
            print("NOt Isomorphic")
            break
        d1[s1[i]]=s2[i]
        d2[s2[i]]=s1[i]
    else:
        print("Isomorphic")



