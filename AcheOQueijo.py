cont=0
print("Olá rato, ache o queijo! - press enter ")
print("Você está na sala")
cont=1
while cont<=3:
  print("""
                    digite o numero 
         ATENÇÃO - VOCÊ SÓ TEM TRÊS TENTATIVAS    
                        Lugares
                  1= Quarto
                  2= Cozinha
                  3= Quintal
                  4= Terraço
                  5= Banheiro
      N u m e r o 
                  :""")
  Lugar=int(input("Digite:"))
  if(Lugar==1):
    print("Nada aqui amigão tente outra vez")
    cont=cont+1
  elif (Lugar==2):
    print("Ainda sem sorte")
    cont=cont+1
  elif (Lugar==3):
    print("Corra de volta, cachorro sem coleira")
    cont=cont+1
  elif (Lugar==4):
    print("VOCÊ ENCONTROU COM ",cont ," tentativa" )
    break
  elif (Lugar==5):
    print("Melhor continuar procurando")
    cont=cont+1
  else:
    print("Inválido")
if cont==0:
    print("Acabaram suas chances")

  

           

     