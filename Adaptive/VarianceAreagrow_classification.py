#无参区域增长分类
import cv2
import numpy as np
import math
import linecache
from sklearn.svm import SVC
import random
from Generalgrowarea import GeneralAreagrow
from sklearn.tree import DecisionTreeClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.naive_bayes import GaussianNB
from sklearn.ensemble import RandomForestClassifier
# def Secondfilter(originalimg, Alternativesseed):
#     resultseeds = []
#     grayimg = cv2.cvtColor(originalimg, cv2.COLOR_BGR2GRAY)
#     graypixelseed = []
#     for i in range(len(Alternativesseed)):
#         graypixelseed.append(grayimg[Alternativesseed[i][0]][Alternativesseed[i][1]])
#     # print(graypixelseed)
#     b = sorted(enumerate(graypixelseed), key=lambda graypixelseed: graypixelseed[1])  # x[1]是因为在enumerate(a)中，a数值在第1位
#     c = [graypixelseed[0] for graypixelseed in b]  # 获取排序好后b坐标,下标在第0位
#     # print(b)
#     # print(c)
#     mid = c[int(len(c) / 2)]
#     q1 = c[int((len(c) - 1) * 1 / 4)]
#     q3 = c[int((len(c) - 1) * 3 / 4)]
#     # print(mid, q1, q3)
#     midseed = Alternativesseed[mid]
#     q1seed = Alternativesseed[q1]
#     q3seed = Alternativesseed[q3]
#     return midseed, q1seed, q3seed








# def Firstfilter(Seeds, Originalimg):#每个点增长出来的所有样本
#     copyseeds = []
#
#     grayimg = cv2.cvtColor(Originalimg, cv2.COLOR_BGR2GRAY)
#     originalseedspixelvalue = []
#     for i in range(len(Seeds)):
#         originalseedspixelvalue.append(grayimg[Seeds[i][0], Seeds[i][1]])
#         copyseeds.append(Seeds[i])
#     originalstd = np.std(originalseedspixelvalue)
#     # print(originalstd)
#     # print(Seeds)
#     # print(len(Seeds))
#
#     seedstd = []
#     seedflags = []
#     directs = [(-1, -1), (0, -1), (1, -1), (1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0)]
#     for i in range(len(Seeds)):
#         visited = np.zeros(shape=(grayimg.shape), dtype=np.uint8)
#         Seed = []
#         centerx, centery = Seeds.pop(0)[:2]
#         Seed.append([centerx, centery])
#         count = 1
#         alternativesseed = []
#         alternativesseed.append([centerx, centery])
#         while len(Seed):
#             seed = Seed.pop(0)
#             x = seed[0]
#             y = seed[1]
#
#             visited[x][y] = 1
#             for direct in directs:
#                 cur_x = x + direct[0]
#                 cur_y = y + direct[1]
#                 # 非法
#                 if cur_x < 0 or cur_y < 0 or cur_x >= visited.shape[0] or cur_y >= visited.shape[1]:
#                     continue
#                 # 没有访问过且属于同一目标
#                 if (not visited[cur_x][cur_y]) and math.fabs(int(grayimg[cur_x][cur_y]) - int(grayimg[x][y])) <= 5:
#                     visited[cur_x][cur_y] = 1
#                     Seed.append((cur_x, cur_y))
#                     count = count + 1
#                     alternativesseed.append([cur_x, cur_y])
#             if count>100:
#                 break
#
#         resultseedspixelvalue = []#该区域内一个样本点增长区域像素值
#         for j in range(len(alternativesseed)):
#             resultseedspixelvalue.append(grayimg[alternativesseed[j][0], alternativesseed[j][1]])
#         seedstd.append(np.std(resultseedspixelvalue))
#
#
#     for i in range(len(seedstd)):
#         seedflags.append(math.fabs(seedstd[i]-originalstd))
#
#     b = sorted(enumerate(seedflags), key=lambda seedflags: seedflags[1])  # x[1]是因为在enumerate(a)中，a数值在第1位
#     c = [seedflags[0] for seedflags in b]  # 获取排序好后b坐标,下标在第0位
#     # print(c)
#     # print(len(c))
#     # print(len(Seeds))
#     firstfilterseeds = []
#     firstfilterseedpixelvalue = []
#     for i in range(int((2/3)*len(c))):
#
#         firstfilterseeds.append(copyseeds[c[i]])
#
#     if len(firstfilterseeds)>3:
#         for i in range(len(firstfilterseeds)):
#             firstfilterseedpixelvalue.append(grayimg[firstfilterseeds[i][0]][firstfilterseeds[i][1]])
#
#         d = sorted(enumerate(firstfilterseedpixelvalue), key=lambda firstfilterseedpixelvalue: firstfilterseedpixelvalue[1])  # x[1]是因为在enumerate(a)中，a数值在第1位
#         e = [firstfilterseedpixelvalue[0] for firstfilterseedpixelvalue in d]  # 获取排序好后b坐标,下标在第0位
#
#         mid = e[int(len(e) / 2)]
#         q1 = e[int((len(e) - 1) * 1 / 4)]
#         q3 = e[int((len(e) - 1) * 3 / 4)]
#         midseed = firstfilterseeds[mid]
#         q1seed = firstfilterseeds[q1]
#         q3seed = firstfilterseeds[q3]
#         # print(midseed,q1seed, q3seed)
#         return midseed, q1seed, q3seed
#     else:
#         return 9999, 9999, 9999
#
#
#
#
#
# def Areagrow(Seeds):#每类上一次增加的全部种子
#     originalimg = cv2.imread("D:\\WorkData\\SampleTest1.1\\Data\\paviaU\\paviaU(60,27,17).tif")
#     resultseed = []
#     grayimg = cv2.cvtColor(originalimg, cv2.COLOR_BGR2GRAY)
#     directs = [(-1, -1), (0, -1), (1, -1), (1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0)]
#     for i in range(len(Seeds)):
#         visited = np.zeros(shape=(grayimg.shape), dtype=np.uint8)
#         Seed = []
#         centerx, centery = Seeds.pop(0)[:2]
#         Seed.append([centerx, centery])
#         count = 1
#         alternativesseed = []
#         while len(Seed):
#             seed = Seed.pop(0)
#             x = seed[0]
#             y = seed[1]
#
#             # visit point (x,y)
#             visited[x][y] = 1
#             for direct in directs:
#                 cur_x = x + direct[0]
#                 cur_y = y + direct[1]
#                 # 非法
#                 if cur_x < 0 or cur_y < 0 or cur_x >= visited.shape[0] or cur_y >= visited.shape[1]:
#                     continue
#                 # 没有访问过且属于同一目标
#                 if (not visited[cur_x][cur_y]) and math.fabs(int(grayimg[cur_x][cur_y]) - int(grayimg[x][y])) <= 5:
#                     visited[cur_x][cur_y] = 1
#                     Seed.append((cur_x, cur_y))
#                     count = count + 1
#                     alternativesseed.append([cur_x, cur_y])#增长的区域样本点
#             if count>200:
#                 break
#
#         if len(alternativesseed)>3:
#             mid, q1, q3 = Firstfilter(alternativesseed, originalimg)
#             if mid != 9999:
#                 resultseed.append(mid)
#                 resultseed.append(q1)
#                 resultseed.append(q3)
#
#     resultimg = np.zeros(shape=(visited.shape), dtype=np.uint8)
#     count = 0
#     for i in range(visited.shape[0]):
#         for j in range(visited.shape[1]):
#             if visited[i][j] == 1:
#                 count = count+1
#                 resultimg[i][j] = 255
#     cv2.imshow('resultimg',resultimg)
#     cv2.waitKey(0)
#     # return visited, resultseed
#     # print(resultseed)
#     return resultseed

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

def Areagrow(Seeds, Img):  # 每类上一次增加的全部种子

    resultseed = []
    grayimg = cv2.cvtColor(Img, cv2.COLOR_BGR2GRAY)
    directs = [(-1, -1), (0, -1), (1, -1), (1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0)]
    sampleMean, sampleStd = Calculateparameter(Seeds, grayimg)
    for i in range(len(Seeds)):
        visited = np.zeros(shape=(grayimg.shape), dtype=np.uint8)
        Seed = []
        centerx, centery = Seeds.pop(0)[:2]
        Seed.append([centerx, centery])
        alternativesseed = []
        calculatealternativeseed = []
        calculatealternativeseed.append([centerx, centery])
        seedmean1 = grayimg[centerx, centery]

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
                if (not visited[cur_x][cur_y]) and grayimg[cur_x][cur_y]>(sampleMean-2*sampleStd) and grayimg[cur_x][cur_y]<(sampleMean+2*sampleStd):
                    visited[cur_x][cur_y] = 1
                    Seed.append((cur_x, cur_y))
                    calculatealternativeseed.append([cur_x, cur_y])
                    alternativesseed.append([cur_x, cur_y])

                seedmean2, seedstd2 = Calculateparameter(calculatealternativeseed, grayimg)
            if math.fabs(seedmean2 - seedmean1) < 0.01 and seedstd2>8:
                break
            else:
                seedmean1 = seedmean2
        firstfilterseeds = []
        if len(alternativesseed) > 5:
            firstfilterseeds = Firstfilter(alternativesseed, Img)
        # if len(firstfilterseeds)>5:#Gaussia采样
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



    # resultimg = np.zeros(shape=(visited.shape), dtype=np.uint8)
    # count = 0
    # for i in range(visited.shape[0]):
    #     for j in range(visited.shape[1]):
    #         if visited[i][j] == 1:
    #             count = count + 1
    #             resultimg[i][j] = 255
    # cv2.imshow('resultimg', resultimg)
    # cv2.waitKey(0)
    # # return visited, resultseed
    # # print(resultseed)
    # return resultseed

def Randomforestoutputgroungtruthmap(Direction1, Direction2, Direction3, Direction4, Direction5, Direction6, Direction7, Direction8, Direction9, Img):
    feature = []
    label = []

    entropyimg = cv2.imread("D:\\Firstwork_2022_9\\AutomaticAreagrow\\data\\Glcm\\entropy.tif")
    for i in range(1, 10):
        for j in range(len(locals()['Direction{0}'.format(i)])):
            x = locals()['Direction{0}'.format(i)][j][0]
            y = locals()['Direction{0}'.format(i)][j][1]
            feature.append([Img[x][y][0], Img[x][y][1], Img[x][y][2], entropyimg[x][y][0]])
            label.append(i)
    feature = np.asarray(feature)
    label = np.asarray(label)


    randomforest = DecisionTreeClassifier(criterion='entropy', splitter='best', max_depth=9, min_samples_split=2,random_state=0)
    randomforest = randomforest.fit(feature, label)

    resultgroundtruthimg = np.zeros((Img.shape[0], Img.shape[1]), dtype=np.uint8)
    combationimg = np.zeros((Img.shape[0], Img.shape[1], 4), np.uint8)
    combationimg[:, :, 0:3] = Img
    combationimg[:, :, 3] = entropyimg[:, :, 0]




    img_reshape = combationimg.reshape([combationimg.shape[0] * combationimg.shape[1], combationimg.shape[2]])
    for i in range(len(img_reshape)):
        predict = randomforest.predict([img_reshape[i]])
        resultgroundtruthimg[int(i / Img.shape[1])][i % Img.shape[1]] = predict
    # cv2.imwrite(readpath + str("oversamplresult_groundtruth.bmp"), resultgroundtruthimg)
    resultimg = np.zeros(Img.shape, dtype=np.uint8)
    for i in range(0, resultgroundtruthimg.shape[0]):
        for j in range(0, resultgroundtruthimg.shape[1]):
            if resultgroundtruthimg[i][j] == 1:
                resultimg[i][j] = (254, 0, 0)
            if resultgroundtruthimg[i][j] == 2:
                resultimg[i][j] = (0, 255, 0)
            if resultgroundtruthimg[i][j] == 3:
                resultimg[i][j] = (0, 0, 255)
            if resultgroundtruthimg[i][j] == 4:
                resultimg[i][j] = (0, 139, 1)
            if resultgroundtruthimg[i][j] == 5:
                resultimg[i][j] = (255, 255, 0)
            if resultgroundtruthimg[i][j] == 6:
                resultimg[i][j] = (254, 0, 255)
            if resultgroundtruthimg[i][j] == 7:
                resultimg[i][j] = (9, 218, 249)
            if resultgroundtruthimg[i][j] == 8:
                resultimg[i][j] = (239, 32, 160)
            if resultgroundtruthimg[i][j] == 9:
                resultimg[i][j] = (96, 48, 176)
    cv2.imwrite("D:\\Firstwork_2022_9\\AutomaticAreagrow\\Experiment1\\RF\\resultimg0.png", resultimg)
    # cv2.imshow("resultimg", resultimg)
    # cv2.waitKey(0)

    return resultgroundtruthimg


def Outputgroungtruthmap(Direction1, Direction2, Direction3, Direction4, Direction5, Direction6, Direction7, Direction8, Direction9, Img):
    feature = []
    label = []
    entropyimg = cv2.imread("D:\\Firstwork_2022_9\\AutomaticAreagrow\\data\\Glcm\\entropy.tif")
    for i in range(1, 10):
        for j in range(len(locals()['Direction{0}'.format(i)])):
            x = locals()['Direction{0}'.format(i)][j][0]
            y = locals()['Direction{0}'.format(i)][j][1]
            feature.append([Img[x][y][0], Img[x][y][1], Img[x][y][2], entropyimg[x][y][0]])
            label.append(i)
    feature = np.asarray(feature)
    label = np.asarray(label)

    svc = SVC(C=1, degree=3, kernel='rbf', gamma=0.001, probability=True)
    svc.fit(feature, label)
    resultgroundtruthimg = np.zeros((Img.shape[0], Img.shape[1]), dtype=np.uint8)
    combationimg = np.zeros((Img.shape[0], Img.shape[1], 4), np.uint8)
    combationimg[:, :, 0:3] = Img
    combationimg[:, :, 3] = entropyimg[:, :, 0]
    img_reshape = combationimg.reshape([combationimg.shape[0] * combationimg.shape[1], combationimg.shape[2]])

    for i in range(len(img_reshape)):
            predict = svc.predict([img_reshape[i]])
            resultgroundtruthimg[int(i / Img.shape[1])][i % Img.shape[1]] = predict
        # cv2.imwrite(readpath + str("oversamplresult_groundtruth.bmp"), resultgroundtruthimg)
    resultimg = np.zeros(Img.shape, dtype=np.uint8)
    for i in range(0, resultgroundtruthimg.shape[0]):
        for j in range(0, resultgroundtruthimg.shape[1]):
            if resultgroundtruthimg[i][j] == 1:
                resultimg[i][j] = (254, 0, 0)
            if resultgroundtruthimg[i][j] == 2:
                resultimg[i][j] = (0, 255, 0)
            if resultgroundtruthimg[i][j] == 3:
                resultimg[i][j] = (0, 0, 255)
            if resultgroundtruthimg[i][j] == 4:
                resultimg[i][j] = (0, 139, 1)
            if resultgroundtruthimg[i][j] == 5:
                resultimg[i][j] = (255, 255, 0)
            if resultgroundtruthimg[i][j] == 6:
                resultimg[i][j] = (254, 0, 255)
            if resultgroundtruthimg[i][j] == 7:
                resultimg[i][j] = (9, 218, 249)
            if resultgroundtruthimg[i][j] == 8:
                resultimg[i][j] = (239, 32, 160)
            if resultgroundtruthimg[i][j] == 9:
                resultimg[i][j] = (96, 48, 176)
    cv2.imwrite("D:\\Firstwork_2022_9\\AutomaticAreagrow\\Experiment1\\SVM\\resultimg0.png", resultimg)
    # cv2.imshow("resultimg", resultimg)
    # cv2.waitKey(0)

    return resultgroundtruthimg
def Knnoutputgroungtruthmap(Direction1, Direction2, Direction3, Direction4, Direction5, Direction6, Direction7, Direction8, Direction9, Img):
    feature = []
    label = []
    entropyimg = cv2.imread("D:\\Firstwork_2022_9\\AutomaticAreagrow\\data\\Glcm\\entropy.tif")
    for i in range(1, 10):
        for j in range(len(locals()['Direction{0}'.format(i)])):
            x = locals()['Direction{0}'.format(i)][j][0]
            y = locals()['Direction{0}'.format(i)][j][1]
            feature.append([Img[x][y][0], Img[x][y][1], Img[x][y][2], entropyimg[x][y][0]])
            label.append(i)
    feature = np.asarray(feature)
    label = np.asarray(label)

    svc = KNeighborsClassifier(n_neighbors=10, weights='distance')
    svc.fit(feature, label)
    resultgroundtruthimg = np.zeros((Img.shape[0], Img.shape[1]), dtype=np.uint8)
    combationimg = np.zeros((Img.shape[0], Img.shape[1], 4), np.uint8)
    combationimg[:, :, 0:3] = Img
    combationimg[:, :, 3] = entropyimg[:, :, 0]
    img_reshape = combationimg.reshape([combationimg.shape[0] * combationimg.shape[1], combationimg.shape[2]])

    for i in range(len(img_reshape)):
            predict = svc.predict([img_reshape[i]])
            resultgroundtruthimg[int(i / Img.shape[1])][i % Img.shape[1]] = predict
        # cv2.imwrite(readpath + str("oversamplresult_groundtruth.bmp"), resultgroundtruthimg)
    resultimg = np.zeros(Img.shape, dtype=np.uint8)
    for i in range(0, resultgroundtruthimg.shape[0]):
        for j in range(0, resultgroundtruthimg.shape[1]):
            if resultgroundtruthimg[i][j] == 1:
                resultimg[i][j] = (254, 0, 0)
            if resultgroundtruthimg[i][j] == 2:
                resultimg[i][j] = (0, 255, 0)
            if resultgroundtruthimg[i][j] == 3:
                resultimg[i][j] = (0, 0, 255)
            if resultgroundtruthimg[i][j] == 4:
                resultimg[i][j] = (0, 139, 1)
            if resultgroundtruthimg[i][j] == 5:
                resultimg[i][j] = (255, 255, 0)
            if resultgroundtruthimg[i][j] == 6:
                resultimg[i][j] = (254, 0, 255)
            if resultgroundtruthimg[i][j] == 7:
                resultimg[i][j] = (9, 218, 249)
            if resultgroundtruthimg[i][j] == 8:
                resultimg[i][j] = (239, 32, 160)
            if resultgroundtruthimg[i][j] == 9:
                resultimg[i][j] = (96, 48, 176)
    cv2.imwrite("D:\\Firstwork_2022_9\\AutomaticAreagrow\\Experiment1\\KNN\\resultimg0.png", resultimg)
    # cv2.imshow("resultimg", resultimg)
    # cv2.waitKey(0)

    return resultgroundtruthimg

def Mlcoutputgroungtruthmap(Direction1, Direction2, Direction3, Direction4, Direction5, Direction6, Direction7, Direction8, Direction9, Img):
    feature = []
    label = []
    entropyimg = cv2.imread("D:\\Firstwork_2022_9\\AutomaticAreagrow\\data\\Glcm\\entropy.tif")
    for i in range(1, 10):
        for j in range(len(locals()['Direction{0}'.format(i)])):
            x = locals()['Direction{0}'.format(i)][j][0]
            y = locals()['Direction{0}'.format(i)][j][1]
            feature.append([Img[x][y][0], Img[x][y][1], Img[x][y][2], entropyimg[x][y][0]])
            label.append(i)
    feature = np.asarray(feature)
    label = np.asarray(label)

    svc = GaussianNB()
    svc.fit(feature, label)
    resultgroundtruthimg = np.zeros((Img.shape[0], Img.shape[1]), dtype=np.uint8)
    combationimg = np.zeros((Img.shape[0], Img.shape[1], 4), np.uint8)
    combationimg[:, :, 0:3] = Img
    combationimg[:, :, 3] = entropyimg[:, :, 0]
    img_reshape = combationimg.reshape([combationimg.shape[0] * combationimg.shape[1], combationimg.shape[2]])

    for i in range(len(img_reshape)):
            predict = svc.predict([img_reshape[i]])
            resultgroundtruthimg[int(i / Img.shape[1])][i % Img.shape[1]] = predict
        # cv2.imwrite(readpath + str("oversamplresult_groundtruth.bmp"), resultgroundtruthimg)
    resultimg = np.zeros(Img.shape, dtype=np.uint8)
    for i in range(0, resultgroundtruthimg.shape[0]):
        for j in range(0, resultgroundtruthimg.shape[1]):
            if resultgroundtruthimg[i][j] == 1:
                resultimg[i][j] = (254, 0, 0)
            if resultgroundtruthimg[i][j] == 2:
                resultimg[i][j] = (0, 255, 0)
            if resultgroundtruthimg[i][j] == 3:
                resultimg[i][j] = (0, 0, 255)
            if resultgroundtruthimg[i][j] == 4:
                resultimg[i][j] = (0, 139, 1)
            if resultgroundtruthimg[i][j] == 5:
                resultimg[i][j] = (255, 255, 0)
            if resultgroundtruthimg[i][j] == 6:
                resultimg[i][j] = (254, 0, 255)
            if resultgroundtruthimg[i][j] == 7:
                resultimg[i][j] = (9, 218, 249)
            if resultgroundtruthimg[i][j] == 8:
                resultimg[i][j] = (239, 32, 160)
            if resultgroundtruthimg[i][j] == 9:
                resultimg[i][j] = (96, 48, 176)
    cv2.imwrite("D:\\Firstwork_2022_9\\AutomaticAreagrow\\Experiment1\\MLC\\resultimg0.png", resultimg)
    # cv2.imshow("resultimg", resultimg)
    # cv2.waitKey(0)

    return resultgroundtruthimg

def FRoutputgroundtruthmap(Direction1, Direction2, Direction3, Direction4, Direction5, Direction6, Direction7, Direction8, Direction9, Img):
    feature = []
    label = []
    entropyimg = cv2.imread("D:\\Firstwork_2022_9\\AutomaticAreagrow\\data\\Glcm\\entropy.tif")
    for i in range(1, 10):
        for j in range(len(locals()['Direction{0}'.format(i)])):
            x = locals()['Direction{0}'.format(i)][j][0]
            y = locals()['Direction{0}'.format(i)][j][1]
            feature.append([Img[x][y][0], Img[x][y][1], Img[x][y][2], entropyimg[x][y][0]])
            label.append(i)
    feature = np.asarray(feature)
    label = np.asarray(label)

    svc = RandomForestClassifier(n_estimators=20, criterion='entropy', random_state=90)

    svc.fit(feature, label)
    resultgroundtruthimg = np.zeros((Img.shape[0], Img.shape[1]), dtype=np.uint8)
    combationimg = np.zeros((Img.shape[0], Img.shape[1], 4), np.uint8)
    combationimg[:, :, 0:3] = Img
    combationimg[:, :, 3] = entropyimg[:, :, 0]
    img_reshape = combationimg.reshape([combationimg.shape[0] * combationimg.shape[1], combationimg.shape[2]])

    for i in range(len(img_reshape)):
        predict = svc.predict([img_reshape[i]])
        resultgroundtruthimg[int(i / Img.shape[1])][i % Img.shape[1]] = predict
    print(".............................")
    # cv2.imwrite(readpath + str("oversamplresult_groundtruth.bmp"), resultgroundtruthimg)
    resultimg = np.zeros(Img.shape, dtype=np.uint8)
    for i in range(0, resultgroundtruthimg.shape[0]):
        for j in range(0, resultgroundtruthimg.shape[1]):
            if resultgroundtruthimg[i][j] == 1:
                resultimg[i][j] = (254, 0, 0)
            if resultgroundtruthimg[i][j] == 2:
                resultimg[i][j] = (0, 255, 0)
            if resultgroundtruthimg[i][j] == 3:
                resultimg[i][j] = (0, 0, 255)
            if resultgroundtruthimg[i][j] == 4:
                resultimg[i][j] = (0, 139, 1)
            if resultgroundtruthimg[i][j] == 5:
                resultimg[i][j] = (255, 255, 0)
            if resultgroundtruthimg[i][j] == 6:
                resultimg[i][j] = (254, 0, 255)
            if resultgroundtruthimg[i][j] == 7:
                resultimg[i][j] = (9, 218, 249)
            if resultgroundtruthimg[i][j] == 8:
                resultimg[i][j] = (239, 32, 160)
            if resultgroundtruthimg[i][j] == 9:
                resultimg[i][j] = (96, 48, 176)
    cv2.imwrite("D:\\Firstwork_2022_9\\AutomaticAreagrow\\Experiment1\\Paviau\\MLC\\resultimg0.png", resultimg)
    # cv2.imshow("resultimg", resultimg)
    # cv2.waitKey(0)

    return resultgroundtruthimg

img = cv2.imread("D:\\Firstwork_2022_9\\AutomaticAreagrow\\data\\paviaU\\paviaU(60,27,17).tif")
grayimg = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
# readpath = "D:\\WorkData\\SampleTest1.1\\Experiment_1\\result\\"
M0directgroup1,M0directgroup2,M0directgroup3,M0directgroup4,M0directgroup5,M0directgroup6,M0directgroup7,M0directgroup8,M0directgroup9 = [[] for x in range(9)]#放坐标[x,y]
with open('D:\\Firstwork_2022_9\\AutomaticAreagrow\\data\\TrainSample\\train.txt', 'r') as train:
    for i in range(1, 10):
        for j in range(1, len(open('D:\\Firstwork_2022_9\\AutomaticAreagrow\\data\\TrainSample\\train.txt').readlines())+1):
            lindata = linecache.getline('D:\\Firstwork_2022_9\\AutomaticAreagrow\\data\\TrainSample\\train.txt', j)
            if int(lindata.split(',')[0]) == i:
                locals()['M0directgroup{0}'.format(i)].append([int(lindata.split(',')[1]), int(lindata.split(',')[2])])

M0groungtruthmap = FRoutputgroundtruthmap(M0directgroup1, M0directgroup2, M0directgroup3, M0directgroup4, M0directgroup5, M0directgroup6, M0directgroup7, M0directgroup8, M0directgroup9, img)
print("....................")
cv2.imwrite("D:\\Firstwork_2022_9\\AutomaticAreagrow\\Experiment1\\Paviau\\MLC\\groundtruthmap0.png", M0groungtruthmap)
groundtruthimg0 = img.copy()
for i in range(1, 10):
    for j in range(len(locals()['M0directgroup{0}'.format(i)])):
        groundx = locals()['M0directgroup{0}'.format(i)][j][0]
        groundy = locals()['M0directgroup{0}'.format(i)][j][1]
        cv2.circle(groundtruthimg0, (groundy, groundx), 2, (0, 0, 0), 1)

cv2.imwrite("D:\\Firstwork_2022_9\\AutomaticAreagrow\\Experiment1\\Paviau\\MLC\\seedimg0.png", groundtruthimg0)
# cv2.imshow("seedimg0", groundtruthimg0)
# cv2.waitKey(0)

M1directgroup1, M1directgroup2, M1directgroup3, M1directgroup4, M1directgroup5, M1directgroup6, M1directgroup7, M1directgroup8, M1directgroup9 = [[] for x in range(9)]#放坐标[x,y]
M0_1alterchosedirectgroup1,M0_1alterchosedirectgroup2,M0_1alterchosedirectgroup3,M0_1alterchosedirectgroup4,M0_1alterchosedirectgroup5,M0_1alterchosedirectgroup6,M0_1alterchosedirectgroup7,M0_1alterchosedirectgroup8,M0_1alterchosedirectgroup9 = [[] for x in range(9)]
groundtruthimg1 = np.zeros(grayimg.shape, np.uint8)
for i in range(1, 10):
    for j in range(len(locals()['M0directgroup{0}'.format(i)])):
        locals()['M1directgroup{0}'.format(i)].append(locals()['M0directgroup{0}'.format(i)][j])
    if i == 4 or i == 7:
        locals()['M0_1alterchosedirectgroup{0}'.format(i)] = GeneralAreagrow(locals()['M0directgroup{0}'.format(i)], img)
    else:
        locals()['M0_1alterchosedirectgroup{0}'.format(i)] = Areagrow(locals()['M0directgroup{0}'.format(i)], img)#######
    for m in range(len(locals()['M0_1alterchosedirectgroup{0}'.format(i)])):
        locals()['M1directgroup{0}'.format(i)].append(locals()['M0_1alterchosedirectgroup{0}'.format(i)][m])
    print(locals()['M1directgroup{0}'.format(i)])
groundtruthimg1 = img.copy()
for i in range(1, 10):
    if i == 1:
        for j in range(len(M1directgroup1)):
            groundx = M1directgroup1[j][0]
            groundy = M1directgroup1[j][1]
            cv2.circle(groundtruthimg1, (groundy, groundx), 1, (254, 0, 0), 1)
            # groundtruthimg1[groundx][groundy] = (254, 0, 0)
    if i == 2:
        for j in range(len(M1directgroup2)):
            groundx = M1directgroup2[j][0]
            groundy = M1directgroup2[j][1]
            cv2.circle(groundtruthimg1, (groundy, groundx), 1, (0, 255, 0), 1)
            # groundtruthimg1[groundx][groundy] = (0, 255, 0)
    if i == 3:
        for j in range(len(M1directgroup3)):
            groundx = M1directgroup3[j][0]
            groundy = M1directgroup3[j][1]
            cv2.circle(groundtruthimg1, (groundy, groundx), 1, (0, 0, 255), 1)
            # groundtruthimg1[groundx][groundy] = (0, 0, 255)
    if i == 4:
        for j in range(len(M1directgroup4)):
            groundx = M1directgroup4[j][0]
            groundy = M1directgroup4[j][1]
            cv2.circle(groundtruthimg1, (groundy, groundx), 1, (0, 139, 1), 1)
            # groundtruthimg1[groundx][groundy] = (0, 139, 1)
    if i == 5:
        for j in range(len(M1directgroup5)):
            groundx = M1directgroup5[j][0]
            groundy = M1directgroup5[j][1]
            cv2.circle(groundtruthimg1, (groundy, groundx), 1, (255, 255, 0), 1)
            # groundtruthimg1[groundx][groundy] = (255, 255, 0)
    if i == 6:
        for j in range(len(M1directgroup6)):
            groundx = M1directgroup6[j][0]
            groundy = M1directgroup6[j][1]
            cv2.circle(groundtruthimg1, (groundy, groundx), 1, (254, 0, 255), 1)
            # groundtruthimg1[groundx][groundy] = (254, 0, 255)
    if i == 7:
        for j in range(len(M1directgroup7)):
            groundx = M1directgroup7[j][0]
            groundy = M1directgroup7[j][1]
            cv2.circle(groundtruthimg1, (groundy, groundx), 1, (9, 218, 249), 1)
            # groundtruthimg1[groundx][groundy] = (9, 218, 249)
    if i == 8:
        for j in range(len(M1directgroup8)):
            groundx = M1directgroup8[j][0]
            groundy = M1directgroup8[j][1]
            cv2.circle(groundtruthimg1, (groundy, groundx), 1, (239, 32, 160), 1)
            # groundtruthimg1[groundx][groundy] = (239, 32, 160)
    if i == 9:
        for j in range(len(M1directgroup9)):
            groundx = M1directgroup9[j][0]
            groundy = M1directgroup9[j][1]
            cv2.circle(groundtruthimg1, (groundy, groundx), 1, (96, 48, 176), 1)
            # groundtruthimg1[groundx][groundy] = (96, 48, 176)


cv2.imwrite("D:\\Firstwork_2022_9\\AutomaticAreagrow\\Experiment1\\Paviau\\MLC\\groundtruthimg1.png", groundtruthimg1)
# cv2.imshow("groundtruthimg1", groundtruthimg1)
# cv2.waitKey(0)
M1groungtruthmap = FRoutputgroundtruthmap(M1directgroup1, M1directgroup2, M1directgroup3, M1directgroup4, M1directgroup5, M1directgroup6, M1directgroup7, M1directgroup8, M1directgroup9, img)
cv2.imwrite("D:\\Firstwork_2022_9\\AutomaticAreagrow\\Experiment1\\Paviau\\MLC\\groundtruthmap1.png", M1groungtruthmap)

M2directgroup1, M2directgroup2, M2directgroup3, M2directgroup4, M2directgroup5, M2directgroup6, M2directgroup7, M2directgroup8, M2directgroup9 = [[] for x in range(9)]#放坐标[x,y]
M1_2alterchosedirectgroup1,M1_2alterchosedirectgroup2,M1_2alterchosedirectgroup3,M1_2alterchosedirectgroup4,M1_2alterchosedirectgroup5,M1_2alterchosedirectgroup6,M1_2alterchosedirectgroup7,M1_2alterchosedirectgroup8,M1_2alterchosedirectgroup9 = [[] for x in range(9)]
for i in range(1, 10):
    for j in range(len(locals()['M1directgroup{0}'.format(i)])):
        locals()['M2directgroup{0}'.format(i)].append(locals()['M1directgroup{0}'.format(i)][j])
    if i == 4 or i == 7:
        locals()['M1_2alterchosedirectgroup{0}'.format(i)] = GeneralAreagrow(locals()['M0_1alterchosedirectgroup{0}'.format(i)], img)
    else:
        locals()['M1_2alterchosedirectgroup{0}'.format(i)] = Areagrow(locals()['M0_1alterchosedirectgroup{0}'.format(i)], img)  #######
    for m in range(len(locals()['M1_2alterchosedirectgroup{0}'.format(i)])):
        locals()['M2directgroup{0}'.format(i)].append(locals()['M1_2alterchosedirectgroup{0}'.format(i)][m])
    print(locals()['M2directgroup{0}'.format(i)])

M2groungtruthmap = FRoutputgroundtruthmap(M2directgroup1, M2directgroup2, M2directgroup3, M2directgroup4, M2directgroup5, M2directgroup6, M2directgroup7, M2directgroup8, M2directgroup9, img)
cv2.imwrite("D:\\Firstwork_2022_9\\AutomaticAreagrow\\Experiment1\\Paviau\\MLC\\groundtruthmap2.png", M2groungtruthmap)

groundtruthimg2 = img.copy()
for i in range(1, 10):
    if i == 1:
        for j in range(len(M2directgroup1)):
            groundx = M2directgroup1[j][0]
            groundy = M2directgroup1[j][1]
            cv2.circle(groundtruthimg2, (groundy, groundx), 1, (254, 0, 0), 1)
            # groundtruthimg2[groundx][groundy] = (254, 0, 0)
    if i == 2:
        for j in range(len(M2directgroup2)):
            groundx = M2directgroup2[j][0]
            groundy = M2directgroup2[j][1]
            cv2.circle(groundtruthimg2, (groundy, groundx), 1, (0, 255, 0), 1)
            # groundtruthimg2[groundx][groundy] = (0, 255, 0)
    if i == 3:
        for j in range(len(M2directgroup3)):
            groundx = M2directgroup3[j][0]
            groundy = M2directgroup3[j][1]
            cv2.circle(groundtruthimg2, (groundy, groundx), 1, (0, 0, 255), 1)
            # groundtruthimg2[groundx][groundy] = (0, 0, 255)
    if i == 4:
        for j in range(len(M2directgroup4)):
            groundx = M2directgroup4[j][0]
            groundy = M2directgroup4[j][1]
            cv2.circle(groundtruthimg2, (groundy, groundx), 1, (0, 139, 1), 1)
            # groundtruthimg2[groundx][groundy] = (0, 139, 1)
    if i == 5:
        for j in range(len(M2directgroup5)):
            groundx = M2directgroup5[j][0]
            groundy = M2directgroup5[j][1]
            cv2.circle(groundtruthimg2, (groundy, groundx), 1, (255, 255, 0), 1)
            # groundtruthimg2[groundx][groundy] = (255, 255, 0)
    if i == 6:
        for j in range(len(M2directgroup6)):
            groundx = M2directgroup6[j][0]
            groundy = M2directgroup6[j][1]
            cv2.circle(groundtruthimg2, (groundy, groundx), 1, (254, 0, 255), 1)
            # groundtruthimg2[groundx][groundy] = (254, 0, 255)
    if i == 7:
        for j in range(len(M2directgroup7)):
            groundx = M2directgroup7[j][0]
            groundy = M2directgroup7[j][1]
            cv2.circle(groundtruthimg2, (groundy, groundx), 1, (9, 218, 249), 1)
            # groundtruthimg2[groundx][groundy] = (9, 218, 249)
    if i == 8:
        for j in range(len(M2directgroup8)):
            groundx = M2directgroup8[j][0]
            groundy = M2directgroup8[j][1]
            cv2.circle(groundtruthimg2, (groundy, groundx), 1, (239, 32, 160), 1)
            # groundtruthimg2[groundx][groundy] = (239, 32, 160)
    if i == 9:
        for j in range(len(M2directgroup9)):
            groundx = M2directgroup9[j][0]
            groundy = M2directgroup9[j][1]
            cv2.circle(groundtruthimg2, (groundy, groundx), 1, (96, 48, 176), 1)
            # groundtruthimg2[groundx][groundy] = (96, 48, 176)

cv2.imwrite("D:\\Firstwork_2022_9\\AutomaticAreagrow\\Experiment1\\Paviau\\MLC\\groundtruthimg2.png", groundtruthimg2)
# cv2.imshow("groundtruthimg2", groundtruthimg2)
# cv2.waitKey(0)


Flags = []
M0_1count1, M0_1count2, M0_1count3, M0_1count4, M0_1count5, M0_1count6, M0_1count7, M0_1count8, M0_1count9 = 0,0,0,0,0,0,0,0,0
M1_2count1, M1_2count2, M1_2count3, M1_2count4, M1_2count5, M1_2count6, M1_2count7, M1_2count8, M1_2count9 = 0,0,0,0,0,0,0,0,0
for i in range(M0groungtruthmap.shape[0]):
    for j in range(M0groungtruthmap.shape[1]):
        if M0groungtruthmap[i][j] == 1 and M1groungtruthmap[i][j] == 1:
            M0_1count1 = M0_1count1+1
        if M0groungtruthmap[i][j] == 2 and M1groungtruthmap[i][j] == 2:
            M0_1count2 = M0_1count2+1
        if M0groungtruthmap[i][j] == 3 and M1groungtruthmap[i][j] == 3:
            M0_1count3 = M0_1count3+1
        if M0groungtruthmap[i][j] == 4 and M1groungtruthmap[i][j] == 4:
            M0_1count4 = M0_1count4+1
        if M0groungtruthmap[i][j] == 5 and M1groungtruthmap[i][j] == 5:
            M0_1count5 = M0_1count5+1
        if M0groungtruthmap[i][j] == 6 and M1groungtruthmap[i][j] == 6:
            M0_1count6 = M0_1count6+1
        if M0groungtruthmap[i][j] == 7 and M1groungtruthmap[i][j] == 7:
            M0_1count7 = M0_1count7+1
        if M0groungtruthmap[i][j] == 8 and M1groungtruthmap[i][j] == 8:
            M0_1count8 = M0_1count8+1
        if M0groungtruthmap[i][j] == 9 and M1groungtruthmap[i][j] == 9:
            M0_1count9 = M0_1count9+1
M0_1match = []
for i in range(1, 10):
    M0_1match.append(locals()['M0_1count{0}'.format(i)]/(M0groungtruthmap.shape[0]*M0groungtruthmap.shape[1]))

for i in range(M1groungtruthmap.shape[0]):
    for j in range(M1groungtruthmap.shape[1]):
        if M1groungtruthmap[i][j] == 1 and M2groungtruthmap[i][j] == 1:
            M1_2count1 = M1_2count1+1
        if M1groungtruthmap[i][j] == 2 and M2groungtruthmap[i][j] == 2:
            M1_2count2 = M1_2count2+1
        if M1groungtruthmap[i][j] == 3 and M2groungtruthmap[i][j] == 3:
            M1_2count3 = M1_2count3+1
        if M1groungtruthmap[i][j] == 4 and M2groungtruthmap[i][j] == 4:
            M1_2count4 = M1_2count4+1
        if M1groungtruthmap[i][j] == 5 and M2groungtruthmap[i][j] == 5:
            M1_2count5 = M1_2count5+1
        if M1groungtruthmap[i][j] == 6 and M2groungtruthmap[i][j] == 6:
            M1_2count6 = M1_2count6+1
        if M1groungtruthmap[i][j] == 7 and M2groungtruthmap[i][j] == 7:
            M1_2count7 = M1_2count1+7
        if M1groungtruthmap[i][j] == 8 and M2groungtruthmap[i][j] == 8:
            M1_2count8 = M1_2count8+1
        if M1groungtruthmap[i][j] == 9 and M2groungtruthmap[i][j] == 9:
            M1_2count9 = M1_2count9+1
M1_2match = []
for i in range(1, 10):
    M1_2match.append(locals()['M1_2count{0}'.format(i)]/(M1groungtruthmap.shape[0]*M1groungtruthmap.shape[1]))

Mdivmatch = []
for i in range(9):
    Mdivmatch.append(math.fabs(M0_1match[i] - M1_2match[i]))
for i in range(9):
    if Mdivmatch[i]<0.0035:
        Flags.append(1)
    else:
        Flags.append(0)

print(Flags)

while Flags[0]!=1 or Flags[1]!=1 or Flags[2]!=1 or Flags[3]!=1 or Flags[4]!=1 or Flags[5]!=1 or Flags[6]!=1 or Flags[7]!=1 or Flags[8]!=1:
    for i in range(1, 10):
        locals()['M0directgroup{0}'.format(i)] = []
        for j in range(len(locals()['M1directgroup{0}'.format(i)])):
            locals()['M0directgroup{0}'.format(i)].append(locals()['M1directgroup{0}'.format(i)][j])
        locals()['M1directgroup{0}'.format(i)] = []
        for j in range(len(locals()['M2directgroup{0}'.format(i)])):
            locals()['M1directgroup{0}'.format(i)] = locals()['M2directgroup{0}'.format(i)]
        locals()['M0_1alterchosedirectgroup{0}'.format(i)] = []
        for j in range(len(locals()['M1_2alterchosedirectgroup{0}'.format(i)])):
            locals()['M0_1alterchosedirectgroup{0}'.format(i)] = locals()['M1_2alterchosedirectgroup{0}'.format(i)]
    M0groungtruthmap = M1groungtruthmap
    M1groungtruthmap = M2groungtruthmap
    M0_1match = M1_2match
    for i in range(9):
        if Flags[i] == 0:
            if i == 3 or i == 6:
                locals()['M1_2alterchosedirectgroup{0}'.format(i+1)] = GeneralAreagrow(locals()['M0_1alterchosedirectgroup{0}'.format(i+1)], img)
            else:
                locals()['M1_2alterchosedirectgroup{0}'.format(i+1)] = Areagrow(locals()['M0_1alterchosedirectgroup{0}'.format(i+1)], img)  #######

            for j in range(len(locals()['M1_2alterchosedirectgroup{0}'.format(i+1)])):
                locals()['M2directgroup{0}'.format(i+1)].append(locals()['M1_2alterchosedirectgroup{0}'.format(i+1)][j])
            print(locals()['M2directgroup{0}'.format(i+1)])
        else:
            print(locals()['M2directgroup{0}'.format(i + 1)])


    M2groungtruthmap = FRoutputgroundtruthmap(M2directgroup1, M2directgroup2, M2directgroup3, M2directgroup4, M2directgroup5, M2directgroup6, M2directgroup7, M2directgroup8, M2directgroup9, img)
    cv2.imwrite("D:\\Firstwork_2022_9\\AutomaticAreagrow\\Experiment1\\Paviau\\MLC\\groundtruthmap3.png", M2groungtruthmap)
    groundtruthimg2 = img.copy()
    for i in range(1, 10):
        if i == 1:
            for j in range(len(M2directgroup1)):
                groundx = M2directgroup1[j][0]
                groundy = M2directgroup1[j][1]
                cv2.circle(groundtruthimg2, (groundy, groundx), 1, (254, 0, 0), 1)
                # groundtruthimg2[groundx][groundy] = (254, 0, 0)
        if i == 2:
            for j in range(len(M2directgroup2)):
                groundx = M2directgroup2[j][0]
                groundy = M2directgroup2[j][1]
                cv2.circle(groundtruthimg2, (groundy, groundx), 1, (0, 255, 0), 1)
                # groundtruthimg2[groundx][groundy] = (0, 255, 0)
        if i == 3:
            for j in range(len(M2directgroup3)):
                groundx = M2directgroup3[j][0]
                groundy = M2directgroup3[j][1]
                cv2.circle(groundtruthimg2, (groundy, groundx), 1, (0, 0, 255), 1)
                # groundtruthimg2[groundx][groundy] = (0, 0, 255)
        if i == 4:
            for j in range(len(M2directgroup4)):
                groundx = M2directgroup4[j][0]
                groundy = M2directgroup4[j][1]
                cv2.circle(groundtruthimg2, (groundy, groundx), 1, (0, 139, 1), 1)
                # groundtruthimg2[groundx][groundy] = (0, 139, 1)
        if i == 5:
            for j in range(len(M2directgroup5)):
                groundx = M2directgroup5[j][0]
                groundy = M2directgroup5[j][1]
                cv2.circle(groundtruthimg2, (groundy, groundx), 1, (255, 255, 0), 1)
                # groundtruthimg2[groundx][groundy] = (255, 255, 0)
        if i == 6:
            for j in range(len(M2directgroup6)):
                groundx = M2directgroup6[j][0]
                groundy = M2directgroup6[j][1]
                cv2.circle(groundtruthimg2, (groundy, groundx), 1, (254, 0, 255), 1)
                # groundtruthimg2[groundx][groundy] = (254, 0, 255)
        if i == 7:
            for j in range(len(M2directgroup7)):
                groundx = M2directgroup7[j][0]
                groundy = M2directgroup7[j][1]
                cv2.circle(groundtruthimg2, (groundy, groundx), 1, (9, 218, 249), 1)
                # groundtruthimg2[groundx][groundy] = (9, 218, 249)
        if i == 8:
            for j in range(len(M2directgroup8)):
                groundx = M2directgroup8[j][0]
                groundy = M2directgroup8[j][1]
                cv2.circle(groundtruthimg2, (groundy, groundx), 1, (239, 32, 160), 1)
                # groundtruthimg2[groundx][groundy] = (239, 32, 160)
        if i == 9:
            for j in range(len(M2directgroup9)):
                groundx = M2directgroup9[j][0]
                groundy = M2directgroup9[j][1]
                cv2.circle(groundtruthimg2, (groundy, groundx), 1, (96, 48, 176), 1)
                # groundtruthimg2[groundx][groundy] = (96, 48, 176)
    cv2.imwrite("D:\\Firstwork_2022_9\\AutomaticAreagrow\\Experiment1\\Paviau\\MLC\\groundtruthimg3.png", groundtruthimg2)
    # cv2.imshow("groundtruthimg3", groundtruthimg2)
    # cv2.waitKey(0)
    M1_2count1, M1_2count2, M1_2count3, M1_2count4, M1_2count5, M1_2count6, M1_2count7, M1_2count8, M1_2count9 = 0,0,0,0,0,0,0,0,0

    for i in range(M1groungtruthmap.shape[0]):
        for j in range(M1groungtruthmap.shape[1]):
            if M1groungtruthmap[i][j] == 1 and M2groungtruthmap[i][j] == 1:
                M1_2count1 = M1_2count1 + 1
            if M1groungtruthmap[i][j] == 2 and M2groungtruthmap[i][j] == 2:
                M1_2count2 = M1_2count2 + 1
            if M1groungtruthmap[i][j] == 3 and M2groungtruthmap[i][j] == 3:
                M1_2count3 = M1_2count3 + 1
            if M1groungtruthmap[i][j] == 4 and M2groungtruthmap[i][j] == 4:
                M1_2count4 = M1_2count4 + 1
            if M1groungtruthmap[i][j] == 5 and M2groungtruthmap[i][j] == 5:
                M1_2count5 = M1_2count5 + 1
            if M1groungtruthmap[i][j] == 6 and M2groungtruthmap[i][j] == 6:
                M1_2count6 = M1_2count6 + 1
            if M1groungtruthmap[i][j] == 7 and M2groungtruthmap[i][j] == 7:
                M1_2count7 = M1_2count1 + 7
            if M1groungtruthmap[i][j] == 8 and M2groungtruthmap[i][j] == 8:
                M1_2count8 = M1_2count8 + 1
            if M1groungtruthmap[i][j] == 9 and M2groungtruthmap[i][j] == 9:
                M1_2count9 = M1_2count9 + 1
    M1_2match = []
    for i in range(1, 10):
        M1_2match.append(locals()['M1_2count{0}'.format(i)] / (M1groungtruthmap.shape[0] * M1groungtruthmap.shape[1]))

    Mdivmatch = []
    for i in range(9):
        Mdivmatch.append(math.fabs(M0_1match[i] - M1_2match[i]))
    for i in range(9):
        if Mdivmatch[i] < 0.0035:
            Flags[i] = 1
        else:
            Flags[i] = 0
    print(Flags)
with open('D:\\Firstwork_2022_9\\AutomaticAreagrow\\Experiment1\\Paviau\\MLC\\' + str('Adapter_edge_growth.txt'), 'w') as test:
    for i in range(9):
        for j in range(len(locals()['M1directgroup{0}'.format(i+1)])):
            x1 = locals()['M1directgroup{0}'.format(i+1)][j][0]
            y1 = locals()['M1directgroup{0}'.format(i + 1)][j][1]
            b = img[x1, y1, 0]
            g = img[x1, y1, 1]
            r = img[x1, y1, 2]
            test.write('%d,%d,%d,%d' % (int(i + 1), b, g, r) + '\n')