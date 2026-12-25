def main() -> None:
    print("Hello from via501e!")



d={"ali":1000,"ayşe":2000};

d["can"]=3000; d["ali"]

d.get("ali", 0)



print(d.get("x"),d.get("x",0),"ali" in d,len(d))


[a+1 for a in [x**2 for x in range(6) if x%2==0]]


(walrus := "ali")


print(walrus);


import random

L=[random.randint(1,100) for _ in range(20)]

display(L)

import re

display(re.sub("a","*","ababa")); 

re.split(r"[,;]\s*","a, b;c")
