def error(i):
	k="AGGTCC"
	while type(k)==str:
		g=input(f"Entrez {i} : ")
		try :
			k=int(g)
		except:
			print("Salopard de merde , j'ai dit un nombre !")
			print(" ")
	return k
	
	
	
n=error("n")
t=1
print(f"Les diviseurs premiers de {n} sont : ")
for i in range(1,int(n)+1):
	if int(n)%i==0 :
		l=0
		for j in range(1,int(i)+1):
			if int(i)%j==0 :
				l+=1
			else :
				continue
		if l==2 :
			t+=1
			print(f"{i} ; diviseur premier n°{t}")
	else:
		continue