import numpy as np

def model(x,y):
    w = 0.0
    b = 0.0
    lr = 0.01
    epochs = 1000
    n = len(x)
    for _ in range(epochs):
        z = w*x + b
        dw = (1/n)*np.sum(x*(z-y))
        db = (1/n)*np.sum(z-y)
        
        w-= lr*dw
        b-= lr*db
    
    print(w,b)
    return w, b