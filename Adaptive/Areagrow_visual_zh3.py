
#无参ZH3自适应区域增长选种子模块化可视化
from pylab import *
import random

import cv2
import numpy as np
import math
import linecache
def Iterationshowimg(Seeds, Iterationoriginalimg, Classtype):#给图标记
    if Classtype == 1:
        for i in range(len(Seeds)):
            cv2.circle(Iterationoriginalimg, (Seeds[i][1], Seeds[i][0]), 1, (36,149,232), 1)
    if Classtype == 2:
        for i in range(len(Seeds)):
            cv2.circle(Iterationoriginalimg, (Seeds[i][1], Seeds[i][0]), 1, (0, 255, 0), 1)
    if Classtype == 3:
        for i in range(len(Seeds)):
            cv2.circle(Iterationoriginalimg, (Seeds[i][1], Seeds[i][0]), 1, (0, 255, 255), 1)
    if Classtype == 4:
        for i in range(len(Seeds)):
            cv2.circle(Iterationoriginalimg, (Seeds[i][1], Seeds[i][0]), 1, (0, 80, 150), 1)
    if Classtype == 5:
        for i in range(len(Seeds)):
            cv2.circle(Iterationoriginalimg, (Seeds[i][1], Seeds[i][0]), 1, (0, 125, 0), 1)
    if Classtype == 6:
        for i in range(len(Seeds)):
            cv2.circle(Iterationoriginalimg, (Seeds[i][1], Seeds[i][0]), 1, (150, 0, 0), 1)
    if Classtype == 7:
        for i in range(len(Seeds)):
            cv2.circle(Iterationoriginalimg, (Seeds[i][1], Seeds[i][0]), 1, (100, 100, 100), 1)

    return Iterationoriginalimg


def Show_Saveimg(Originalimg, Path):#保存每次标记图片
    cv2.imwrite(Path + str('img.tif'), Originalimg)
    cv2.imshow("img", Originalimg)
    cv2.waitKey(0)


def GaussiaStatic(Originalimg, Seeds):#对增长区域进行抽样
    grayimg = cv2.cvtColor(Originalimg, cv2.COLOR_BGR2GRAY)
    graypixelseed = []
    for i in range(len(Seeds)):
        graypixelseed.append(grayimg[Seeds[i][0]][Seeds[i][1]])

    b = sorted(enumerate(graypixelseed), key=lambda graypixelseed: graypixelseed[1])  # x[1]是因为在enumerate(a)中，a数值在第1位
    c = [graypixelseed[0] for graypixelseed in b]  # 获取排序好后b坐标,下标在第0位

    mid = c[int(len(c) / 2)]
    q1 = c[int((len(c) - 1) * 1 / 4)]
    q3 = c[int((len(c) - 1) * 3 / 4)]
    # q2 = c[int((len(c) - 1) * 3 / 8)]
    # q4 = c[int((len(c) - 1) * 5 / 8)]

    midseed = Seeds[mid]
    q1seed = Seeds[q1]
    q3seed = Seeds[q3]
    # q2seed = Seeds[q2]
    # q4seed = Seeds[q4]

    return midseed, q1seed, q3seed
#
#
def Calculatemean(Seeds, Originalimg):#计算均值和方差
    grayimg = cv2.cvtColor(Originalimg, cv2.COLOR_BGR2GRAY)
    Seedspixelvalue = []
    for i in range(len(Seeds)):
        Seedspixelvalue.append(grayimg[Seeds[i][0], Seeds[i][1]])
    sampleMean = np.mean(Seedspixelvalue)  # 随机点的均值和方差
    sampleStd = np.std(Seedspixelvalue)
    return sampleMean, sampleStd

def AutomaticAreagrow(Seeds, Originalimg):#区域增长

    resultseed = []  # 存放增长区域选出的种子
    grayimg = cv2.cvtColor(Originalimg, cv2.COLOR_BGR2GRAY)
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
                    alternativesseed.append([cur_x, cur_y])  # 增长的区域样本点
            if count > 500:
                break

        if len(alternativesseed) > 4:
            midseed, q1seed, q3seed = GaussiaStatic(Originalimg, alternativesseed)
            resultseed.append(midseed)
            resultseed.append(q1seed)
            resultseed.append(q3seed)
            # resultseed.append(q2seed)
            # resultseed.append(q4seed)
    return resultseed

def Calculateflags(SampleMean0, SampleMean1):
    SampleMeandiv = []
    Flags = []
    for i in range(len(SampleMean0)):
        SampleMeandiv.append(math.fabs(SampleMean0[i] - SampleMean1[i]))
        if SampleMeandiv[i] < 0.001:
            Flags.append(1)
        else:
            Flags.append(0)
    return Flags


if __name__ == '__main__':
    path = 'D:\\WorkData\\'

    img = cv2.imread("D:\\WorkData\\SampleTest1.1\\Data\\ZH3\\zh3.tif")#获取小样本数据并分类存储到数组
    grayimg = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    M0directgroup1,M0directgroup2,M0directgroup3,M0directgroup4,M0directgroup5,M0directgroup6,M0directgroup7 = [[] for x in range(7)]#放坐标[x,y]
    with open('D:\\WorkData\\zh3train.txt', 'r') as train:
        for i in range(1, 8):
            for j in range(1, len(open('D:\\WorkData\\zh3train.txt').readlines())+1):
                lindata = linecache.getline('D:\\WorkData\\zh3train.txt', j)
                if int(lindata.split(',')[0]) == i:
                    locals()['M0directgroup{0}'.format(i)].append([int(lindata.split(',')[1]), int(lindata.split(',')[2])])


    iterationoriginalimg = img.copy()
    SampleMean0 = []
    for i in range(1, 8):
        print(locals()['M0directgroup{0}'.format(i)])
        iterationoriginalimg = Iterationshowimg(locals()['M0directgroup{0}'.format(i)], iterationoriginalimg, i)
        mean0, std0 = Calculatemean(locals()['M0directgroup{0}'.format(i)], img)
        SampleMean0.append(mean0)
    print(SampleMean0)
    Show_Saveimg(iterationoriginalimg, path)


    M1directgroup1, M1directgroup2, M1directgroup3, M1directgroup4, M1directgroup5, M1directgroup6, M1directgroup7 = [[] for x in range(7)]#放坐标[x,y]
    M0_1alterchosedirectgroup1,M0_1alterchosedirectgroup2,M0_1alterchosedirectgroup3,M0_1alterchosedirectgroup4,M0_1alterchosedirectgroup5,M0_1alterchosedirectgroup6,M0_1alterchosedirectgroup7 = [[] for x in range(7)]
    SampleMean1 = []
    for i in range(1, 8):
        for j in range(len(locals()['M0directgroup{0}'.format(i)])):
            locals()['M1directgroup{0}'.format(i)].append(locals()['M0directgroup{0}'.format(i)][j])
        locals()['M0_1alterchosedirectgroup{0}'.format(i)] = AutomaticAreagrow(locals()['M0directgroup{0}'.format(i)], img)
        for m in range(len(locals()['M0_1alterchosedirectgroup{0}'.format(i)])):
            locals()['M1directgroup{0}'.format(i)].append(locals()['M0_1alterchosedirectgroup{0}'.format(i)][m])
        print(locals()['M1directgroup{0}'.format(i)])
        mean1, std1 = Calculatemean(locals()['M1directgroup{0}'.format(i)], img)
        SampleMean1.append(mean1)
        iterationoriginalimg = Iterationshowimg(locals()['M0_1alterchosedirectgroup{0}'.format(i)], iterationoriginalimg, i)
    print(SampleMean1)
    Show_Saveimg(iterationoriginalimg, path)



    Flags = Calculateflags(SampleMean0, SampleMean1)

    print(Flags)



    while Flags[0]!=1 or Flags[1]!=1 or Flags[2]!=1 or Flags[3]!=1 or Flags[4]!=1 or Flags[5]!=1 or Flags[6]!=1:
        SampleMean0 = []
        for i in range(1, 8):
            locals()['M0directgroup{0}'.format(i)] = []
            for j in range(len(locals()['M1directgroup{0}'.format(i)])):
                locals()['M0directgroup{0}'.format(i)].append(locals()['M1directgroup{0}'.format(i)][j])
            SampleMean0.append(SampleMean1[i-1])


        for i in range(len(Flags)):
            if Flags[i] == 0:
                locals()['M0_1alterchosedirectgroup{0}'.format(i+1)] = AutomaticAreagrow(locals()['M0_1alterchosedirectgroup{0}'.format(i+1)], img)
                iterationoriginalimg = Iterationshowimg(locals()['M0_1alterchosedirectgroup{0}'.format(i+1)],iterationoriginalimg, i+1)
                for j in range(len(locals()['M0_1alterchosedirectgroup{0}'.format(i+1)])):
                    locals()['M1directgroup{0}'.format(i+1)].append(locals()['M0_1alterchosedirectgroup{0}'.format(i+1)][j])
                print(locals()['M1directgroup{0}'.format(i+1)])
            else:
                print(locals()['M1directgroup{0}'.format(i + 1)])

        SampleMean1 = []
        for i in range(1,8):
            mean1, std1 = Calculatemean(locals()['M1directgroup{0}'.format(i)], img)
            SampleMean1.append(mean1)

        print(SampleMean1)
        Show_Saveimg(iterationoriginalimg, path)

        Flags = Calculateflags(SampleMean0, SampleMean1)
        print(Flags)

