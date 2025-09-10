#declarações

a = int(input("Digite o valor de a:  "))
b = int(input("Digite o valor de b:  "))
c = 0

def soma():
    c=a+b
    print("A soma de a + b é: ", c) 
    return c

def main():
    c=soma()
    d = int(c)+1
    print("O valor de d é: ", d)


if __name__ == "__main__":
    main()