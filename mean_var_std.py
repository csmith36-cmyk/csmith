import numpy as np
import pandas as pd
def calculate():
    listInput = input('Give me 9 integers in a list')
    userList = listInput.split()
    if len(userList) != 9:
        print('Value Error: List must contain nine numbers')#
        return
    for i in range(len(userList)):
        userList[i] = int(userList[i])
    userArray = np.array(userList)
    userMatrix = userArray.reshape(3,3)
    print(userMatrix)
    dictionary = {
        'mean' : [userMatrix.mean(axis = 0).tolist() , userMatrix.mean(axis = 1).tolist(), userMatrix.mean().tolist()],
        'variance' : [userMatrix.var(axis = 0).tolist() , userMatrix.var(axis = 1).tolist(), userMatrix.var().tolist()],
        'standard deviation' : [userMatrix.std(axis = 0).tolist() , userMatrix.std(axis = 1).tolist(), userMatrix.std().tolist()],
        'max' : [userMatrix.max(axis = 0).tolist() , userMatrix.max(axis = 1).tolist(), userMatrix.max().tolist()],
        'min' : [userMatrix.min(axis = 0).tolist() , userMatrix.min(axis = 1).tolist(), userMatrix.min().tolist()],
        'sum' : [userMatrix.sum(axis = 0).tolist() , userMatrix.sum(axis = 1).tolist(), userMatrix.sum().tolist()]
    }
    print(dictionary)
calculate()
