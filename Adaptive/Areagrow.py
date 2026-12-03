
import cv2
import numpy as np
import math
import linecache
#普通区域增长
# def Areagrow(Seeds):#每类上一次增加的全部种子
#     originalimg = cv2.imread("D:\\WorkData\\SampleTest1.1\\Data\\ZH3\\zh3.tif")
#     grayimg = cv2.cvtColor(originalimg, cv2.COLOR_BGR2GRAY)
#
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
#             if count>500:
#                 break
#
#
#         for i in range(visited.shape[0]):
#             for j in range(visited.shape[1]):
#                 if visited[i][j] == 1:
#                     originalimg[i][j] = (0,0,255)
#         cv2.imshow('resultimg',originalimg)
#         cv2.waitKey(0)
#     cv2.imwrite("D:\\WorkData\\growimg.tif", originalimg)
#
#
#
# img = cv2.imread("D:\\WorkData\\SampleTest1.1\\Data\\ZH3\\zh3.tif")
# readpath = "D:\\WorkData\\"
# grayimg = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
# M0directgroup1,M0directgroup2,M0directgroup3,M0directgroup4,M0directgroup5,M0directgroup6,M0directgroup7 = [[] for x in range(7)]#放坐标[x,y]
# with open('D:\\WorkData\\zh3train.txt', 'r') as train:
#     for i in range(1, 8):
#         for j in range(1, len(open('D:\\WorkData\\zh3train.txt').readlines())+1):
#             lindata = linecache.getline('D:\\WorkData\\zh3train.txt', j)
#             if int(lindata.split(',')[0]) == i:
#                 locals()['M0directgroup{0}'.format(i)].append([int(lindata.split(',')[1]), int(lindata.split(',')[2])])
#
#
#
#
#
# M1directgroup1, M1directgroup2, M1directgroup3, M1directgroup4, M1directgroup5, M1directgroup6, M1directgroup7 = [[] for x in range(7)]#放坐标[x,y]
# M0_1alterchosedirectgroup1,M0_1alterchosedirectgroup2,M0_1alterchosedirectgroup3,M0_1alterchosedirectgroup4,M0_1alterchosedirectgroup5,M0_1alterchosedirectgroup6,M0_1alterchosedirectgroup7 = [[] for x in range(7)]
# groundtruthimg1 = np.zeros(grayimg.shape, np.uint8)
# for i in range(1, 8):
#     locals()['M0_1alterchosedirectgroup{0}'.format(i)] = Areagrow(locals()['M0directgroup{0}'.format(i)])

#无参数区域增长
def Calculateparameter(Seeds, img):
    Seedspixelvalue = []
    for i in range(len(Seeds)):
        Seedspixelvalue.append(img[Seeds[i][0], Seeds[i][1]])
    sampleMean = np.mean(Seedspixelvalue)#随机点的均值和方差
    sampleStd = np.std(Seedspixelvalue)
    return sampleMean, sampleStd

def Areagrow(Seeds):  # 每类上一次增加的全部种子
    originalimg = cv2.imread("D:\\WorkData\\SampleTest1.1\\Data\\paviaU\\paviaU(60,27,17).tif")
    grayimg = cv2.cvtColor(originalimg, cv2.COLOR_BGR2GRAY)
    directs = [(-1, -1), (0, -1), (1, -1), (1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0)]
    sampleMean, sampleStd = Calculateparameter(Seeds, grayimg)
    resultimg = np.zeros(shape=(grayimg.shape), dtype=np.uint8)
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



        for i in range(visited.shape[0]):
            for j in range(visited.shape[1]):
                if visited[i][j] == 1:
                    resultimg[i][j] = 255
    cv2.imshow('resultimg', resultimg)
    cv2.waitKey(0)



img = cv2.imread("D:\\WorkData\\SampleTest1.1\\Data\\paviaU\\paviaU(60,27,17).tif")
readpath = "D:\\WorkData\\"
grayimg = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
M0directgroup1,M0directgroup2,M0directgroup3,M0directgroup4,M0directgroup5,M0directgroup6,M0directgroup7, M0directgroup8, M0directgroup9 = [[] for x in range(9)]#放坐标[x,y]
with open("D:\\WorkData\\train3.txt", 'r') as train:
    for i in range(1, 10):
        for j in range(1, len(open("D:\\WorkData\\train3.txt").readlines())+1):
            lindata = linecache.getline("D:\\WorkData\\train3.txt", j)
            if int(lindata.split(',')[0]) == i:
                locals()['M0directgroup{0}'.format(i)].append([int(lindata.split(',')[1]), int(lindata.split(',')[2])])


M1directgroup1, M1directgroup2, M1directgroup3, M1directgroup4, M1directgroup5, M1directgroup6, M1directgroup7, M1directgroup8, M1directgroup9 = [[] for x in range(9)]#放坐标[x,y]
M0_1alterchosedirectgroup1,M0_1alterchosedirectgroup2,M0_1alterchosedirectgroup3,M0_1alterchosedirectgroup4,M0_1alterchosedirectgroup5,M0_1alterchosedirectgroup6,M0_1alterchosedirectgroup7, M0_1alterchosedirectgroup8, M0_1alterchosedirectgroup9 = [[] for x in range(9)]
groundtruthimg1 = np.zeros(grayimg.shape, np.uint8)
for i in range(1, 10):
    locals()['M0_1alterchosedirectgroup{0}'.format(i)] = Areagrow(locals()['M0directgroup{0}'.format(i)])