import cv2
import numpy as np
import math
import random
def Firstfilter(Seeds, Originalimg):  # 每个点增长出来的所有样本
    grayimg = cv2.cvtColor(Originalimg, cv2.COLOR_BGR2GRAY)
    copyseeds = []
    originalseedspixelvalue = []
    for i in range(len(Seeds)):
        originalseedspixelvalue.append(grayimg[Seeds[i][0], Seeds[i][1]])
        copyseeds.append(Seeds[i])
    originalstd = np.std(originalseedspixelvalue)


    seedstd = []
    seedflags = []
    directs = [(-1, -1), (0, -1), (1, -1), (1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0)]
    for i in range(len(Seeds)):
        visited = np.zeros(shape=(grayimg.shape), dtype=np.uint8)
        Seed = []
        centerx, centery = Seeds.pop(0)[:2]
        Seed.append([centerx, centery])
        count = 1
        alternativesseed = []
        alternativesseed.append([centerx, centery])
        while len(Seed):
            seed = Seed.pop(0)
            x = seed[0]
            y = seed[1]

            visited[x][y] = 1
            for direct in directs:
                cur_x = x + direct[0]
                cur_y = y + direct[1]
                # 非法
                if cur_x < 0 or cur_y < 0 or cur_x >= visited.shape[0] or cur_y >= visited.shape[1]:
                    continue
                # 没有访问过且属于同一目标
                if (not visited[cur_x][cur_y]) and math.fabs(int(grayimg[cur_x][cur_y]) - int(grayimg[x][y])) <= 5:
                    visited[cur_x][cur_y] = 1
                    Seed.append((cur_x, cur_y))
                    count = count + 1
                    alternativesseed.append([cur_x, cur_y])
            if count > 30:
                break

        resultseedspixelvalue = []  # 该区域内一个样本点增长区域像素值
        for j in range(len(alternativesseed)):
            resultseedspixelvalue.append(grayimg[alternativesseed[j][0], alternativesseed[j][1]])
        seedstd.append(np.std(resultseedspixelvalue))

    for i in range(len(seedstd)):
        seedflags.append(math.fabs(seedstd[i] - originalstd))

    b = sorted(enumerate(seedflags), key=lambda seedflags: seedflags[1])  # x[1]是因为在enumerate(a)中，a数值在第1位
    c = [seedflags[0] for seedflags in b]  # 获取排序好后b坐标,下标在第0位
    # print(c)
    # print(len(c))
    # print(len(Seeds))
    firstfilterseeds = []
    firstfilterseedpixelvalue = []
    for i in range(int((2 / 3) * len(c))):
        firstfilterseeds.append(copyseeds[c[i]])

    return firstfilterseeds


def Calculateparameter(Seeds, img):
    Seedspixelvalue = []
    for i in range(len(Seeds)):
        Seedspixelvalue.append(img[Seeds[i][0], Seeds[i][1]])
    sampleMean = np.mean(Seedspixelvalue)#随机点的均值和方差
    sampleStd = np.std(Seedspixelvalue)
    return sampleMean, sampleStd

# def Gaussiasampling(Seeds, Img):
#     MAX_num = 99999999
#     alternativesseedpixelvalue = []
#     for j in range(len(Seeds)):
#         alternativesseedpixelvalue.append(Img[Seeds[j][0], Seeds[j][1]])
#
#     samplemean, samplestd = Calculateparameter(Seeds, Img)
#     firstscope = [samplemean-samplestd, samplemean+samplestd]
#     firstscopeseed = []
#     secondrightscopeseed = []
#     secondleftscopeseed = []
#
#
#     for i in range(len(alternativesseedpixelvalue)):
#         if alternativesseedpixelvalue[i]>=firstscope[0] and alternativesseedpixelvalue[i]<=firstscope[1]:
#             firstscopeseed.append(Seeds[i])
#         if alternativesseedpixelvalue[i]<firstscope[0] and alternativesseedpixelvalue[i]>=(samplemean-1.5*samplestd):
#             secondleftscopeseed.append(Seeds[i])
#         if alternativesseedpixelvalue[i]>firstscope[1] and alternativesseedpixelvalue[i]<=(samplemean+1.5*samplestd):
#             secondrightscopeseed.append(Seeds[i])
#     if len(secondleftscopeseed):
#         leftrandom = random.randint(0, len(secondleftscopeseed)-1)
#     else:
#         leftrandom = MAX_num
#     if len(secondrightscopeseed):
#         rightrandom = random.randint(0, len(secondrightscopeseed)-1)
#     else:
#         rightrandom = MAX_num
#     if len(firstscopeseed)>=3:
#         fistscoperandom1 = random.randint(0, len(firstscopeseed)-1)
#         fistscoperandom2 = random.randint(0, len(firstscopeseed) - 1)
#         fistscoperandom3 = random.randint(0, len(firstscopeseed) - 1)
#     else:
#         fistscoperandom1 = MAX_num
#         fistscoperandom2 = MAX_num
#         fistscoperandom3 = MAX_num
#
#     if leftrandom == MAX_num:
#         leftseed = []
#     else:
#         leftseed = secondleftscopeseed[leftrandom]
#     if rightrandom == MAX_num:
#         rightseed = []
#     else:
#         rightseed = secondrightscopeseed[rightrandom]
#     if fistscoperandom1 == MAX_num:
#         mid1seed = []
#         mid2seed = []
#         mid3seed = []
#     else:
#
#         mid1seed = firstscopeseed[fistscoperandom1]
#         mid2seed = firstscopeseed[fistscoperandom2]
#         mid3seed = firstscopeseed[fistscoperandom3]
#
#
#     return leftseed, mid1seed,mid2seed,mid3seed,rightseed

def Gaussiasampling(Seeds, Img):
    firstfilterseedpixelvalue = []
    for i in range(len(Seeds)):
        firstfilterseedpixelvalue.append(Img[Seeds[i][0]][Seeds[i][1]])

    d = sorted(enumerate(firstfilterseedpixelvalue),
               key=lambda firstfilterseedpixelvalue: firstfilterseedpixelvalue[1])  # x[1]是因为在enumerate(a)中，a数值在第1位
    e = [firstfilterseedpixelvalue[0] for firstfilterseedpixelvalue in d]  # 获取排序好后b坐标,下标在第0位

    mid = e[int(len(e) / 2)]
    q1 = e[int((len(e) - 1) * 1 / 4)]
    q3 = e[int((len(e) - 1) * 3 / 4)]
    midseed = Seeds[mid]
    q1seed = Seeds[q1]
    q3seed = Seeds[q3]
    # print(midseed,q1seed, q3seed)
    return midseed, q1seed, q3seed


def GeneralAreagrow(Seeds, Img):#每类上一次增加的全部种子

    grayimg = cv2.cvtColor(Img, cv2.COLOR_BGR2GRAY)
    resultseed = []
    directs = [(-1, -1), (0, -1), (1, -1), (1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0)]
    for i in range(len(Seeds)):
        visited = np.zeros(shape=(grayimg.shape), dtype=np.uint8)
        Seed = []
        centerx, centery = Seeds.pop(0)[:2]
        Seed.append([centerx, centery])
        count = 1
        alternativesseed = []
        while len(Seed):
            seed = Seed.pop(0)
            x = seed[0]
            y = seed[1]

            # visit point (x,y)
            visited[x][y] = 1
            for direct in directs:
                cur_x = x + direct[0]
                cur_y = y + direct[1]
                # 非法
                if cur_x < 0 or cur_y < 0 or cur_x >= visited.shape[0] or cur_y >= visited.shape[1]:
                    continue
                # 没有访问过且属于同一目标
                if (not visited[cur_x][cur_y]) and math.fabs(int(grayimg[cur_x][cur_y]) - int(grayimg[x][y])) <= 5:
                    visited[cur_x][cur_y] = 1
                    Seed.append((cur_x, cur_y))
                    count = count + 1
                    alternativesseed.append([cur_x, cur_y])#增长的区域样本点
            if count>100:
                break
        firstfilterseeds = []
        if len(alternativesseed) > 5:
            firstfilterseeds = Firstfilter(alternativesseed, Img)
        # if len(firstfilterseeds) > 5:#Gaussia采样
        #     leftseed, mid1seed, mid2seed, mid3seed, rightseed = Gaussiasampling(firstfilterseeds, grayimg)
        #     if len(leftseed):
        #         resultseed.append(leftseed)
        #     if len(mid1seed):
        #         resultseed.append(mid1seed)
        #         resultseed.append(mid2seed)
        #         resultseed.append(mid3seed)
        #     if len(rightseed):
        #         resultseed.append(rightseed)
        if len(firstfilterseeds)>3:
            leftseed, midseed,rightseed = Gaussiasampling(firstfilterseeds, grayimg)
            resultseed.append(leftseed)
            resultseed.append(midseed)
            resultseed.append(rightseed)

    return resultseed
