#抽样方法：Systematic samplig等距抽样，Stratified samplig分层抽样，Cluster sampling整群抽样
import random
import cv2
import numpy as np
def Systematicsamplig(Seeds, N):
    #Seeds为整体，这里是区域增长出来像素坐标列表,N为抽样数目，等距抽取样本
    Seeds = np.random.shuffle(Seeds)#打乱数组体现随机性
    classwidth = int(len(Seeds)/N)
    point = random.randint(0, classwidth-1)
    resultseeds = []
    for i in range(N):
        resultseeds.append(Seeds[i*N+point])
    return resultseeds


def Stratifiedsampling(Seeds, N, Originalimg, Classnumber):
    #分层抽样，整体样本按某种特征排序，分为若干层，每层随机抽样,N为抽样个数Classnumber为层数
    resultseeds = []
    grayimg = cv2.cvtColor(Originalimg, cv2.COLOR_BGR2GRAY)
    graypixelseed = []
    for i in range(len(Seeds)):
        graypixelseed.append(grayimg[Seeds[i][0]][Seeds[i][1]])
    # print(graypixelseed)
    b = sorted(enumerate(graypixelseed), key=lambda graypixelseed: graypixelseed[1])  # x[1]是因为在enumerate(a)中，a数值在第1位
    c = [graypixelseed[0] for graypixelseed in b]  # 获取排序好后b坐标,下标在第0位
    # print(b)
    # print(c)
    samplenumber = int(len(Seeds)/Classnumber)#每层样本个数
    for i in range(Classnumber):
        for j in range(int(N/Classnumber)):
            resultseeds.append(Seeds[c[random.randint(i*samplenumber, (i+1)*samplenumber)]])

    return resultseeds



def Clustersampling(Seeds, N, Classnumber):
    #N抽样个数，Classnumber群数
    resultseeds = []
    Seeds = np.random.shuffle(Seeds)  # 打乱数组体现随机性
    classseednumber = int(len(Seeds)/Classnumber)#每组种子数
    pickclassnumber = int(N/classseednumber)#要选几组
    randomnumber = N%Classnumber
    for i in range(pickclassnumber):
        n = random.randint(0, Classnumber-1)

        for j in range(n*classseednumber, (n+1)*classseednumber):
            resultseeds.append(Seeds[j])
    for i in range(randomnumber):
        resultseeds.append(Seeds[random.randint(0, len(Seeds)-1)])
    return resultseeds


def Gaussiasampling(Seeds, N, Originalimg):
    resultseeds = []
    grayimg = cv2.cvtColor(Originalimg, cv2.COLOR_BGR2GRAY)
    graypixelseed = []
    for i in range(len(Seeds)):
        graypixelseed.append(grayimg[Seeds[i][0]][Seeds[i][1]])
    mean = np.mean(graypixelseed)
    std = np.std(graypixelseed)
    firstscope = []
    secondleftscope = []
    secondrightscope = []
    for i in range(len(graypixelseed)):
        if graypixelseed[i]>(mean-std) and graypixelseed[i]<(mean+std):
            firstscope.append(Seeds[i])
        if graypixelseed[i]>(mean-2*std) and graypixelseed[i]<(mean-std):
            secondleftscope.append(Seeds[i])
        if graypixelseed[i]>(mean+std) and graypixelseed[i]<(mean+2*std):
            secondrightscope.append(Seeds[i])
    totalseeds = len(firstscope)+len(secondrightscope)+len(secondleftscope)
    for i in range(int(N*(len(firstscope)/totalseeds))):
        j = random.randint(0, len(firstscope)-1)
        resultseeds.append(firstscope[j])
    for i in range(int(N*(len(secondleftscope)/totalseeds))):
        j = random.randint(0, len(secondleftscope) - 1)
        resultseeds.append(secondleftscope[j])
    for i in range(int(N*(len(secondrightscope)/totalseeds))):
        j = random.randint(0, len(secondrightscope) - 1)
        resultseeds.append(secondrightscope[j])
    return resultseeds

def Calcuateseedvalue(Seed, Originalimg):

    Seedfeaturevalue = anumber
    return Seedfeaturevalue
def Multsampling(Seeds, Originalimg, N):
    seedfeaturevalue = []
    for i in range(len(Seeds)):#该fenature可以有很多，这里以两个为例
        seedvalue1 = Calcuateseedvalue(Seeds[i], Originalimg)
        seedvalue2 = Calcuateseedvalue(Seeds[i], Originalimg)
        seedfeaturevalue.append([seedvalue1, seedvalue2])






# graypixelseed = [3, 9, 5, 2, 3]
# b = sorted(enumerate(graypixelseed), key=lambda graypixelseed: graypixelseed[1])  # x[1]是因为在enumerate(a)中，a数值在第1位
# c = [graypixelseed[0] for graypixelseed in b]  # 获取排序好后b坐标,下标在第0位
# print(b)
# print(c)


