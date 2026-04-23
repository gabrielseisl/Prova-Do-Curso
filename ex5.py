presente=[]

p1=(input("digite um presente: "))
p2=(input("digite um presente: "))
p3=(input("digite um presente: "))
p4=(input("digite um presente: "))
p5=(input("digite um presente: "))
    
presente=[p1,p2,p3,p4,p5]
    
print("lista de presentes:")
for i, item in enumerate(presente, start=1):
    print(f"{i}. {item}")

p6=(input("algum outro presente?: "))

presente.append(p6)
    

print("lista atualizada:")
for i, presente in enumerate(presente,start=1):
    print(f"{i}. {presente}")