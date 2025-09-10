#imports

import numpy as np

X=np.random.rand(5)
W=np.random.rand(5)
b=1
v=0
u=0


def juncaoAditiva():
    u = 0
    print(X)
    print(W)
    for i in range(len(X)):
        v=X[i]*W[i]
        u=u+v
        print(v)
        return u

    u=u-b
    print("O valor de u é: ", u)

def main():
    z = juncaoAditiva()
    print("O valor de u é: ", u)
    if(z>=0):
        y=1
        print("a rede neural disparou, y é: ", y)
    elif(z<0):
        y=0
        print("a rede neural não disparou, y é: ", y)


if __name__ == "__main__":
    main()