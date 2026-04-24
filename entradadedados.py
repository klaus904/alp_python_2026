while True:
    print("""\nCALCULADORA DO ALAELSON:
    1 - adição
    2 - subtração
    3 - multipicação
    4 - divisão
          """)
    
    n1 = float(input("Primeiro num: "))
    n2 = float(input("Segundo num: "))
    o = int(input("operação: "))


    if o == 1:
        print(f"{n1} + {n2} = {n1+n2}")
        continue

    elif o == 2:
        if n1 < n2:
            print(f"\n{n1} é menor que {n2}!")
            continue
        else:
            print(f"\n{n1} - {n2} = {n1-n2}")
            continue

    elif o == 3:
        print(f"\n{n1} x {n2} = {n1*n2}")
        continue

    elif o == 4:
        print(f"\n{n1} : {n2} = {n1/n2:.1f}")
        continue



#input("liandra:")
#input("digite sua idade:")
#input("digite sua altura:")
