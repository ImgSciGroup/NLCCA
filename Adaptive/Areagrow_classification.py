
from pylab import *
import random

import cv2
import numpy as np
import math
import linecache
from sklearn.svm import SVC

# def Staticbetterseed(originalimg, Alternativesseed):#对增长种子进行区域增长计算方差判断该种子点是否是混合像元，根据方差排序计算均值并划分3δ区域，对3δ进行随机抽样
#     MAX_num = 99999999
#     Seeds = []
#     for i in range(len(Alternativesseed)):
#         Seeds.append(Alternativesseed[i])
#     grayimg = cv2.cvtColor(originalimg, cv2.COLOR_BGR2GRAY)
#     Alternativesseedstd = []
#     directs = [(-1, -1), (0, -1), (1, -1), (1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0)]
#     for i in range(len(Alternativesseed)):
#         visited = np.zeros(shape=(grayimg.shape), dtype=np.uint8)
#         Seed = []
#         centerx, centery = Alternativesseed.pop(0)[:2]
#         Seed.append([centerx, centery])
#         count = 1
#         alternativesseed = []
#         alternativesseed.append([centerx, centery])
#         while len(Seed):
#             seed = Seed.pop(0)
#             x = seed[0]
#             y = seed[1]
#             visited[x][y] = 1
#             for direct in directs:
#                 cur_x = x + direct[0]
#                 cur_y = y + direct[1]
#                 # 非法
#                 if cur_x < 0 or cur_y < 0 or cur_x >= visited.shape[0] or cur_y >= visited.shape[1]:
#                     continue
#                 # 没有访问过且属于同一目标
#                 if (not visited[cur_x][cur_y]) and math.fabs(int(grayimg[cur_x][cur_y]) - int(grayimg[x][y])) <= 7:
#                     visited[cur_x][cur_y] = 1
#                     Seed.append((cur_x, cur_y))
#                     count = count + 1
#                     alternativesseed.append([cur_x, cur_y])
#             if count > 30:
#                 break
#         alternativesseedpixelvalue = []
#         for j in range(len(alternativesseed)):
#             alternativesseedpixelvalue.append(grayimg[alternativesseed[j][0], alternativesseed[j][1]])
#         b = 0
#         sum1 = 0
#         pj = sum(alternativesseedpixelvalue) / len(alternativesseedpixelvalue)
#         for a in range(len(alternativesseedpixelvalue)):
#             b = (alternativesseedpixelvalue[a] - pj) ** 2
#             sum1 = b + sum1
#         Alternativesseedstd.append((sum1 / len(alternativesseedpixelvalue)) ** 0.5)
#
#     mean = np.mean(Alternativesseedstd)
#     std = np.std(Alternativesseedstd)
#
#     first1rightscopeseed = []
#     first1leftscopeseed = []
#     first2rightscopeseed = []
#     first2leftscopeseed = []
#     secondrightscopeseed = []
#     secondleftscopeseed = []
#
#
#     for i in range(len(Alternativesseedstd)):
#         if Alternativesseedstd[i]>=mean and Alternativesseedstd[i]<=(mean+0.5*std):
#             first1rightscopeseed.append(Seeds[i])
#         if Alternativesseedstd[i]<=mean and Alternativesseedstd[i]>=(mean-0.5*std):
#             first1leftscopeseed.append(Seeds[i])
#         if Alternativesseedstd[i]>(mean+0.5*std) and Alternativesseedstd[i]<=(mean+1*std):
#             first2rightscopeseed.append(Seeds[i])
#         if Alternativesseedstd[i]<(mean-0.5*std) and Alternativesseedstd[i]>=(mean-1*std):
#             first2leftscopeseed.append(Seeds[i])
#         if Alternativesseedstd[i]<(mean-1*std) and Alternativesseedstd[i]>=(mean-1.5*std):
#             secondleftscopeseed.append(Seeds[i])
#         if Alternativesseedstd[i]>(mean+1*std) and Alternativesseedstd[i]<=(mean+1.5*std):
#             secondrightscopeseed.append(Seeds[i])
#
#
#     if len(secondleftscopeseed):
#         leftrandom = random.randint(0, len(secondleftscopeseed)-1)
#     else:
#         leftrandom = MAX_num
#     if len(secondrightscopeseed):
#         rightrandom = random.randint(0, len(secondrightscopeseed)-1)
#     else:
#         rightrandom = MAX_num
#
#     if len(first2leftscopeseed):
#         first2leftscoperandom = random.randint(0, len(first2leftscopeseed)-1)
#     else:
#         first2leftscoperandom = MAX_num
#
#     if len(first1leftscopeseed):
#         first1leftscoperandom = random.randint(0, len(first1leftscopeseed) - 1)
#     else:
#         first1leftscoperandom = MAX_num
#
#     if len(first1rightscopeseed):
#         first1rightscoperandom = random.randint(0, len(first1rightscopeseed) - 1)
#     else:
#         first1rightscoperandom = MAX_num
#
#     if len(first2rightscopeseed):
#         first2rightscoperandom = random.randint(0, len(first2rightscopeseed) - 1)
#     else:
#         first2rightscoperandom = MAX_num
#
#     if leftrandom == MAX_num:
#         secondleftseed = []
#     else:
#         secondleftseed = secondleftscopeseed[leftrandom]
#     if first2leftscoperandom == MAX_num:
#         first2leftseed = []
#     else:
#         first2leftseed = first2leftscopeseed[first2leftscoperandom]
#     if first1leftscoperandom == MAX_num:
#         first1leftseed = []
#     else:
#         first1leftseed = first1leftscopeseed[first1leftscoperandom]
#     if first1rightscoperandom == MAX_num:
#         first1rightseed = []
#     else:
#         first1rightseed = first1rightscopeseed[first1rightscoperandom]
#     if first2rightscoperandom == MAX_num:
#         first2rightseed = []
#     else:
#         first2rightseed = first2rightscopeseed[first2rightscoperandom]
#     if rightrandom == MAX_num:
#         secondrightseed = []
#     else:
#         secondrightseed = secondrightscopeseed[rightrandom]
#
#
#     return secondleftseed, first2leftseed,first1leftseed,first1rightseed,first2rightseed, secondrightseed


# def Staticbetterseed(originalimg, Alternativesseed):#对增长种子进行区域增长计算方差判断该种子点是否是混合像元，根据方差排序计算均值并划分3δ区域，对3δ进行随机抽样
#     MAX_num = 99999999
#     Seeds = []
#     for i in range(len(Alternativesseed)):
#         Seeds.append(Alternativesseed[i])
#     grayimg = cv2.cvtColor(originalimg, cv2.COLOR_BGR2GRAY)
#     Alternativesseedstd = []
#     directs = [(-1, -1), (0, -1), (1, -1), (1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0)]
#     for i in range(len(Alternativesseed)):
#         visited = np.zeros(shape=(grayimg.shape), dtype=np.uint8)
#         Seed = []
#         centerx, centery = Alternativesseed.pop(0)[:2]
#         Seed.append([centerx, centery])
#         count = 1
#         alternativesseed = []
#         alternativesseed.append([centerx, centery])
#         while len(Seed):
#             seed = Seed.pop(0)
#             x = seed[0]
#             y = seed[1]
#             visited[x][y] = 1
#             for direct in directs:
#                 cur_x = x + direct[0]
#                 cur_y = y + direct[1]
#                 # 非法
#                 if cur_x < 0 or cur_y < 0 or cur_x >= visited.shape[0] or cur_y >= visited.shape[1]:
#                     continue
#                 # 没有访问过且属于同一目标
#                 if (not visited[cur_x][cur_y]) and math.fabs(int(grayimg[cur_x][cur_y]) - int(grayimg[x][y])) <= 7:
#                     visited[cur_x][cur_y] = 1
#                     Seed.append((cur_x, cur_y))
#                     count = count + 1
#                     alternativesseed.append([cur_x, cur_y])
#             if count > 30:
#                 break
#         alternativesseedpixelvalue = []
#         for j in range(len(alternativesseed)):
#             alternativesseedpixelvalue.append(grayimg[alternativesseed[j][0], alternativesseed[j][1]])
#         b = 0
#         sum1 = 0
#         pj = sum(alternativesseedpixelvalue) / len(alternativesseedpixelvalue)
#         for a in range(len(alternativesseedpixelvalue)):
#             b = (alternativesseedpixelvalue[a] - pj) ** 2
#             sum1 = b + sum1
#         Alternativesseedstd.append((sum1 / len(alternativesseedpixelvalue)) ** 0.5)
#
#     mean = np.mean(Alternativesseedstd)
#     std = np.std(Alternativesseedstd)
#
#     firstscope = [mean-std, mean+std]
#     firstscopeseed = []
#     secondrightscopeseed = []
#     secondleftscopeseed = []
#
#
#     for i in range(len(Alternativesseedstd)):
#         if Alternativesseedstd[i]>=firstscope[0] and Alternativesseedstd[i]<=firstscope[1]:
#             firstscopeseed.append(Seeds[i])
#         if Alternativesseedstd[i]<firstscope[0] and Alternativesseedstd[i]>=(mean-1.5*std):
#             secondleftscopeseed.append(Seeds[i])
#         if Alternativesseedstd[i]>firstscope[1] and Alternativesseedstd[i]<=(mean+1.5*std):
#             secondrightscopeseed.append(Seeds[i])
#
#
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





# def Calculateparameter(Seeds, img):
#     Seedspixelvalue = []
#     for i in range(len(Seeds)):
#         Seedspixelvalue.append(img[Seeds[i][0], Seeds[i][1]])
#     sampleMean = np.mean(Seedspixelvalue)#随机点的均值和方差
#     sampleStd = np.std(Seedspixelvalue)
#     return sampleMean, sampleStd
#
#
# def Automaticgrow(Seeds, Originalimg):
#
#     resultseed = []  # 存放增长区域选出的种子
#     grayimg = cv2.cvtColor(Originalimg, cv2.COLOR_BGR2GRAY)
#     directs = [(-1, -1), (0, -1), (1, -1), (1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0)]
#     sampleMean, sampleStd = Calculateparameter(Seeds, grayimg)
#
#     for i in range(len(Seeds)):
#         visited = np.zeros(shape=(grayimg.shape), dtype=np.uint8)
#         Seed = []#每一个随机点进行区域增长
#         centerx, centery = Seeds.pop(0)[:2]
#         Seed.append([centerx, centery])
#         alternativesseed = []#存放区域增长的点，不包括初始点
#         calculatealternativeseed = []#存放区域增长的点，包括初始点用来计算均值和方差，如果不包含初始点，初始化均值和方差都为0是不对的
#         calculatealternativeseed.append([centerx, centery])
#         seedmean1 = np.mean(calculatealternativeseed)
#         while len(Seed):
#             seed = Seed.pop(0)
#             x = seed[0]
#             y = seed[1]
#             visited[x][y] = 1
#             for direct in directs:
#                 cur_x = x + direct[0]
#                 cur_y = y + direct[1]
#                 # 非法
#                 if cur_x < 0 or cur_y < 0 or cur_x >= visited.shape[0] or cur_y >= visited.shape[1]:
#                     continue
#                 # 没有访问过且属于同一目标
#                 if (not visited[cur_x][cur_y]) and grayimg[cur_x][cur_y]>(sampleMean-1.8*sampleStd) and grayimg[cur_x][cur_y]<(sampleMean+1.8*sampleStd):
#                     visited[cur_x][cur_y] = 1
#                     Seed.append((cur_x, cur_y))
#                     calculatealternativeseed.append([cur_x, cur_y])
#                     alternativesseed.append([cur_x, cur_y])
#
#             seedmean2, seedstd2 = Calculateparameter(calculatealternativeseed, grayimg)
#             if math.fabs(seedmean2 - seedmean1) < 0.1 and seedstd2 > 8:
#                 break
#             else:
#                 seedmean1 = seedmean2
#         # print(alternativesseed)
#         if len(alternativesseed)>2:
#
#             leftseed, mid1seed, mid2seed, mid3seed, rightseed = Staticbetterseed(Originalimg, alternativesseed)
#             if len(leftseed):
#                 resultseed.append(leftseed)
#             if len(mid1seed):
#                 resultseed.append(mid1seed)
#                 resultseed.append(mid2seed)
#                 resultseed.append(mid3seed)
#             if len(rightseed):
#                 resultseed.append(rightseed)
#
#     return resultseed
#
# def Save_Showimg(Resultgroundtruthimg, Originalimg):#根据真值图绘制分类结果图
#     resultimg = np.zeros(Originalimg.shape, dtype=np.uint8)
#     for i in range(0, Resultgroundtruthimg.shape[0]):
#         for j in range(0, Resultgroundtruthimg.shape[1]):
#             if Resultgroundtruthimg[i][j] == 1:
#                 resultimg[i][j] = (254, 0, 0)
#             if Resultgroundtruthimg[i][j] == 2:
#                 resultimg[i][j] = (0, 255, 0)
#             if Resultgroundtruthimg[i][j] == 3:
#                 resultimg[i][j] = (0, 0, 255)
#             if Resultgroundtruthimg[i][j] == 4:
#                 resultimg[i][j] = (0, 139, 1)
#             if Resultgroundtruthimg[i][j] == 5:
#                 resultimg[i][j] = (255, 255, 0)
#             if Resultgroundtruthimg[i][j] == 6:
#                 resultimg[i][j] = (254, 0, 255)
#             if Resultgroundtruthimg[i][j] == 7:
#                 resultimg[i][j] = (9, 218, 249)
#             if Resultgroundtruthimg[i][j] == 8:
#                 resultimg[i][j] = (239, 32, 160)
#             if Resultgroundtruthimg[i][j] == 9:
#                 resultimg[i][j] = (96, 48, 176)
#     cv2.imwrite("D:\\WorkData\\resultimg0.png", resultimg)
#     cv2.imshow("resultimg", resultimg)
#     cv2.waitKey(0)
#
#
#
# def Outputgroungtruthmap(Direction1, Direction2, Direction3, Direction4, Direction5, Direction6, Direction7, Direction8, Direction9, Originalimg):
#     feature = []
#     label = []
#     for i in range(1, 10):
#         for j in range(len(locals()['Direction{0}'.format(i)])):
#             x = locals()['Direction{0}'.format(i)][j][0]
#             y = locals()['Direction{0}'.format(i)][j][1]
#             feature.append([Originalimg[x][y][0], Originalimg[x][y][1], Originalimg[x][y][2]])
#             label.append(i)
#     feature = np.asarray(feature)
#     label = np.asarray(label)
#
#     svc = SVC(C=1, degree=3, kernel='rbf', gamma=0.01, probability=True)
#     svc.fit(feature, label)
#     resultgroundtruthimg = np.zeros((Originalimg.shape[0],Originalimg.shape[1]), dtype=np.uint8)
#     img_reshape = Originalimg.reshape([Originalimg.shape[0] * Originalimg.shape[1], Originalimg.shape[2]])
#     for i in range(len(img_reshape)):
#         predict = svc.predict([img_reshape[i]])
#         resultgroundtruthimg[int(i / Originalimg.shape[1])][i % Originalimg.shape[1]] = predict
#     # cv2.imwrite(readpath + str("oversamplresult_groundtruth.bmp"), resultgroundtruthimg)
#     Save_Showimg(resultgroundtruthimg, Originalimg)
#     return resultgroundtruthimg
#
#
# def Showchoseseed(Originalimg, Seeds, Classtype):#根据每次迭代绘制所选种子分布图，种子颜色与colormodel.txt对应
#     if Classtype == 1:
#         for j in range(len(Seeds)):
#             groundx = Seeds[j][0]
#             groundy = Seeds[j][1]
#             Originalimg[groundx][groundy] = (254, 0, 0)
#     if Classtype == 2:
#         for j in range(len(Seeds)):
#             groundx = Seeds[j][0]
#             groundy = Seeds[j][1]
#             Originalimg[groundx][groundy] = (0, 255, 0)
#     if Classtype == 3:
#         for j in range(len(Seeds)):
#             groundx = Seeds[j][0]
#             groundy = Seeds[j][1]
#             Originalimg[groundx][groundy] = (0, 0, 255)
#     if Classtype == 4:
#         for j in range(len(Seeds)):
#             groundx = Seeds[j][0]
#             groundy = Seeds[j][1]
#             Originalimg[groundx][groundy] = (0, 139, 1)
#     if Classtype == 5:
#         for j in range(len(Seeds)):
#             groundx = Seeds[j][0]
#             groundy = Seeds[j][1]
#             Originalimg[groundx][groundy] = (255, 255, 0)
#     if Classtype == 6:
#         for j in range(len(Seeds)):
#             groundx = Seeds[j][0]
#             groundy = Seeds[j][1]
#             Originalimg[groundx][groundy] = (254, 0, 255)
#     if Classtype == 7:
#         for j in range(len(Seeds)):
#             groundx = Seeds[j][0]
#             groundy = Seeds[j][1]
#             Originalimg[groundx][groundy] = (9, 218, 249)
#     if Classtype == 8:
#         for j in range(len(Seeds)):
#             groundx = Seeds[j][0]
#             groundy = Seeds[j][1]
#             Originalimg[groundx][groundy] = (239, 32, 160)
#     if Classtype == 9:
#         for j in range(len(Seeds)):
#             groundx = Seeds[j][0]
#             groundy = Seeds[j][1]
#             Originalimg[groundx][groundy] = (96, 48, 176)
#     return Originalimg
#
# def Imgsave_show(Img, Path):
#     cv2.imwrite(Path, Img)
#     cv2.imshow("showimg", Img)
#     cv2.waitKey(0)
#
# def Addtoseed(Beforeseeds, Growseeds, Afterseeds, Originalimg):
#     for j in range(len(Beforeseeds)):
#         Afterseeds.append(Beforeseeds[j])
#     Addseeds = Automaticgrow(Growseeds, Originalimg)
#     for m in range(len(Addseeds)):
#         Afterseeds.append(Addseeds[m])
#     print(Afterseeds)
#     return Addseeds, Afterseeds
#
# def CalculateMatch(Mbeforegroungtruthmap, Maftergroundtruthmap, Mcount1, Mcount2, Mcount3, Mcount4, Mcount5, Mcount6, Mcount7, Mcount8, Mcount9):#计算每类是否达到标准，在下一次不必增长
#     for i in range(Mbeforegroungtruthmap.shape[0]):
#         for j in range(Mbeforegroungtruthmap.shape[1]):
#             if Mbeforegroungtruthmap[i][j] == 1 and Maftergroundtruthmap[i][j] == 1:
#                 Mcount1 = Mcount1 + 1
#             if Mbeforegroungtruthmap[i][j] == 2 and Maftergroundtruthmap[i][j] == 2:
#                 Mcount1 = Mcount1 + 1
#             if Mbeforegroungtruthmap[i][j] == 3 and Maftergroundtruthmap[i][j] == 3:
#                 Mcount1 = Mcount1 + 1
#             if Mbeforegroungtruthmap[i][j] == 4 and Maftergroundtruthmap[i][j] == 4:
#                 Mcount1 = Mcount1 + 1
#             if Mbeforegroungtruthmap[i][j] == 5 and Maftergroundtruthmap[i][j] == 5:
#                 Mcount1 = Mcount1 + 1
#             if Mbeforegroungtruthmap[i][j] == 6 and Maftergroundtruthmap[i][j] == 6:
#                 Mcount1 = Mcount1 + 1
#             if Mbeforegroungtruthmap[i][j] == 7 and Maftergroundtruthmap[i][j] == 7:
#                 Mcount1 = Mcount1 + 1
#             if Mbeforegroungtruthmap[i][j] == 8 and Maftergroundtruthmap[i][j] == 8:
#                 Mcount1 = Mcount1 + 1
#             if Mbeforegroungtruthmap[i][j] == 9 and Maftergroundtruthmap[i][j] == 9:
#                 Mcount1 = Mcount1 + 1
#     Mmatch = []
#     for i in range(1, 10):
#         Mmatch.append(locals()['Mcount{0}'.format(i)] / (Mbeforegroungtruthmap.shape[0] * Mbeforegroungtruthmap.shape[1]))
#     return Mmatch
#
# if __name__ == '__main__':
#
#     img = cv2.imread("D:\\WorkData\\SampleTest1.1\\Data\\paviaU\\paviaU(60,27,17).tif")
#     grayimg = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
#     readpath = "D:\\WorkData\\SampleTest1.1\\Experiment_1\\result\\"
#     M0directgroup1,M0directgroup2,M0directgroup3,M0directgroup4,M0directgroup5,M0directgroup6,M0directgroup7,M0directgroup8,M0directgroup9 = [[] for x in range(9)]#放坐标[x,y]
#     with open('D:\\WorkData\\train1.txt', 'r') as train:
#         for i in range(1, 10):
#             for j in range(1, len(open('D:\\WorkData\\train1.txt').readlines())+1):
#                 lindata = linecache.getline('D:\\WorkData\\train1.txt', j)
#                 if int(lindata.split(',')[0]) == i:
#                     locals()['M0directgroup{0}'.format(i)].append([int(lindata.split(',')[1]), int(lindata.split(',')[2])])
#
#
#     M0groungtruthmap = Outputgroungtruthmap(M0directgroup1, M0directgroup2, M0directgroup3, M0directgroup4, M0directgroup5, M0directgroup6, M0directgroup7, M0directgroup8, M0directgroup9, img)
#     cv2.imwrite("D:\\WorkData\\groundtruthmap0.png", M0groungtruthmap)
#     groundtruthimg0 = img.copy()
#     for i in range(1, 10):
#         groundtruthimg0 = Showchoseseed(groundtruthimg0, locals()['M0directgroup{0}'.format(i)], i)
#     Imgsave_show(groundtruthimg0, "D:\\WorkData\\seedimg0.png")
#
#
#     M1directgroup1, M1directgroup2, M1directgroup3, M1directgroup4, M1directgroup5, M1directgroup6, M1directgroup7, M1directgroup8, M1directgroup9 = [[] for x in range(9)]#放坐标[x,y]
#     M0_1alterchosedirectgroup1,M0_1alterchosedirectgroup2,M0_1alterchosedirectgroup3,M0_1alterchosedirectgroup4,M0_1alterchosedirectgroup5,M0_1alterchosedirectgroup6,M0_1alterchosedirectgroup7,M0_1alterchosedirectgroup8,M0_1alterchosedirectgroup9 = [[] for x in range(9)]
#     groundtruthimg1 = np.zeros(grayimg.shape, np.uint8)
#     for i in range(1, 10):
#         locals()['M0_1alterchosedirectgroup{0}'.format(i)], locals()['M1directgroup{0}'.format(i)] = Addtoseed(locals()['M0directgroup{0}'.format(i)], locals()['M0directgroup{0}'.format(i)], locals()['M1directgroup{0}'.format(i)], img)
#
#     groundtruthimg1 = img.copy()
#     for i in range(1, 10):
#         groundtruthimg1 = Showchoseseed(groundtruthimg1, locals()['M1directgroup{0}'.format(i)], i)
#     Imgsave_show(groundtruthimg1, "D:\\WorkData\\seedimg1.png")
#
#     M1groungtruthmap = Outputgroungtruthmap(M1directgroup1, M1directgroup2, M1directgroup3, M1directgroup4, M1directgroup5, M1directgroup6, M1directgroup7, M1directgroup8, M1directgroup9, img)
#     cv2.imwrite("D:\\WorkData\\groundtruthmap1.png", M1groungtruthmap)
#
#
#
#     M2directgroup1, M2directgroup2, M2directgroup3, M2directgroup4, M2directgroup5, M2directgroup6, M2directgroup7, M2directgroup8, M2directgroup9 = [[] for x in range(9)]#放坐标[x,y]
#     M1_2alterchosedirectgroup1,M1_2alterchosedirectgroup2,M1_2alterchosedirectgroup3,M1_2alterchosedirectgroup4,M1_2alterchosedirectgroup5,M1_2alterchosedirectgroup6,M1_2alterchosedirectgroup7,M1_2alterchosedirectgroup8,M1_2alterchosedirectgroup9 = [[] for x in range(9)]
#     for i in range(1, 10):
#         locals()['M1_2alterchosedirectgroup{0}'.format(i)], locals()['M2directgroup{0}'.format(i)] = Addtoseed(locals()['M1directgroup{0}'.format(i)], locals()['M0_1alterchosedirectgroup{0}'.format(i)], locals()['M2directgroup{0}'.format(i)], img)
#     M2groungtruthmap = Outputgroungtruthmap(M2directgroup1, M2directgroup2, M2directgroup3, M2directgroup4, M2directgroup5, M2directgroup6, M2directgroup7, M2directgroup8, M2directgroup9, img)
#     cv2.imwrite("D:\\WorkData\\groundtruthmap2.png", M2groungtruthmap)
#
#     groundtruthimg2 = img.copy()
#     for i in range(1, 10):
#         groundtruthimg2 = Showchoseseed(groundtruthimg2, locals()['M2directgroup{0}'.format(i)], i)
#     Imgsave_show(groundtruthimg2, "D:\\WorkData\\seedimg2.png")
#
#
#     Flags = []
#     M0_1count1, M0_1count2, M0_1count3, M0_1count4, M0_1count5, M0_1count6, M0_1count7, M0_1count8, M0_1count9 = 0,0,0,0,0,0,0,0,0
#     M1_2count1, M1_2count2, M1_2count3, M1_2count4, M1_2count5, M1_2count6, M1_2count7, M1_2count8, M1_2count9 = 0,0,0,0,0,0,0,0,0
#     M0_1match = CalculateMatch(M0groungtruthmap, M1groungtruthmap, M0_1count1, M0_1count2, M0_1count3, M0_1count4, M0_1count5, M0_1count6, M0_1count7, M0_1count8, M0_1count9)
#
#     M1_2match = CalculateMatch(M1groungtruthmap, M2groungtruthmap, M1_2count1, M1_2count2, M1_2count3, M1_2count4, M1_2count5, M1_2count6, M1_2count7, M1_2count8, M1_2count9)
#
#
#     Mdivmatch = []
#     for i in range(9):
#         Mdivmatch.append(math.fabs(M0_1match[i] - M1_2match[i]))
#     for i in range(9):
#         if Mdivmatch[i]<0.0001:
#             Flags.append(1)
#         else:
#             Flags.append(0)
#
#     print(Flags)
#
#     while Flags[0]!=1 or Flags[1]!=1 or Flags[2]!=1 or Flags[3]!=1 or Flags[4]!=1 or Flags[5]!=1 or Flags[6]!=1 or Flags[7]!=1 or Flags[8]!=1:
#         for i in range(1, 10):
#             locals()['M0directgroup{0}'.format(i)] = []
#             for j in range(len(locals()['M1directgroup{0}'.format(i)])):
#                 locals()['M0directgroup{0}'.format(i)].append(locals()['M1directgroup{0}'.format(i)][j])
#             locals()['M1directgroup{0}'.format(i)] = []
#             for j in range(len(locals()['M2directgroup{0}'.format(i)])):
#                 locals()['M1directgroup{0}'.format(i)] = locals()['M2directgroup{0}'.format(i)]
#             locals()['M0_1alterchosedirectgroup{0}'.format(i)] = []
#             for j in range(len(locals()['M1_2alterchosedirectgroup{0}'.format(i)])):
#                 locals()['M0_1alterchosedirectgroup{0}'.format(i)] = locals()['M1_2alterchosedirectgroup{0}'.format(i)]
#         M0groungtruthmap = M1groungtruthmap
#         M1groungtruthmap = M2groungtruthmap
#         M0_1match = M1_2match
#         for i in range(9):
#             if Flags[i] == 0:
#                 locals()['M1_2alterchosedirectgroup{0}'.format(i+1)] = Automaticgrow(locals()['M0_1alterchosedirectgroup{0}'.format(i+1)], img)
#                 for j in range(len(locals()['M1_2alterchosedirectgroup{0}'.format(i+1)])):
#                     locals()['M2directgroup{0}'.format(i+1)].append(locals()['M1_2alterchosedirectgroup{0}'.format(i+1)][j])
#                 print(locals()['M2directgroup{0}'.format(i+1)])
#             else:
#                 print(locals()['M2directgroup{0}'.format(i + 1)])
#
#
#         M2groungtruthmap = Outputgroungtruthmap(M2directgroup1, M2directgroup2, M2directgroup3, M2directgroup4, M2directgroup5, M2directgroup6, M2directgroup7, M2directgroup8, M2directgroup9, img)
#         cv2.imwrite("D:\\WorkData\\groundtruthmap3.png", M2groungtruthmap)
#         groundtruthimg2 = img.copy()
#         for i in range(1, 10):
#             groundtruthimg2 = Showchoseseed(groundtruthimg2, locals()['M2directgroup{0}'.format(i)], i)
#         Imgsave_show(groundtruthimg2, "D:\\WorkData\\seedimg2.png")
#
#         M1_2count1, M1_2count2, M1_2count3, M1_2count4, M1_2count5, M1_2count6, M1_2count7, M1_2count8, M1_2count9 = 0,0,0,0,0,0,0,0,0
#         M1_2match = CalculateMatch(M1groungtruthmap, M2groungtruthmap, M1_2count1, M1_2count2, M1_2count3, M1_2count4,M1_2count5, M1_2count6, M1_2count7, M1_2count8, M1_2count9)
#
#
#         Mdivmatch = []
#         for i in range(9):
#             Mdivmatch.append(math.fabs(M0_1match[i] - M1_2match[i]))
#         for i in range(9):
#             if Mdivmatch[i] < 0.0001:
#                 Flags[i] = 1
#             else:
#                 Flags[i] = 0
#         print(Flags)
    # with open(readpath + str('Adapter_edge_growth.txt'), 'w') as test:
    #     for i in range(9):
    #         for j in range(len(locals()['M1directgroup{0}'.format(i+1)])):
    #             x1 = locals()['M1directgroup{0}'.format(i+1)][j][0]
    #             y1 = locals()['M1directgroup{0}'.format(i + 1)][j][1]
    #             b = img[x1, y1, 0]
    #             g = img[x1, y1, 1]
    #             r = img[x1, y1, 2]
    #             test.write('%d,%d,%d,%d' % (int(i + 1), b, g, r) + '\n')


######################################################################################################
#2022.9.5std改进


def Firstfilter(Seeds, Originalimg):#每个点增长出来的所有样本
    copyseeds = []

    grayimg = cv2.cvtColor(Originalimg, cv2.COLOR_BGR2GRAY)
    originalseedspixelvalue = []
    for i in range(len(Seeds)):
        originalseedspixelvalue.append(grayimg[Seeds[i][0], Seeds[i][1]])
        copyseeds.append(Seeds[i])
    originalstd = np.std(originalseedspixelvalue)
    # print(originalstd)
    # print(Seeds)
    # print(len(Seeds))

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
            if count>100:
                break

        resultseedspixelvalue = []#该区域内一个样本点增长区域像素值
        for j in range(len(alternativesseed)):
            resultseedspixelvalue.append(grayimg[alternativesseed[j][0], alternativesseed[j][1]])
        seedstd.append(np.std(resultseedspixelvalue))


    for i in range(len(seedstd)):
        seedflags.append(math.fabs(seedstd[i]-originalstd))

    b = sorted(enumerate(seedflags), key=lambda seedflags: seedflags[1])  # x[1]是因为在enumerate(a)中，a数值在第1位
    c = [seedflags[0] for seedflags in b]  # 获取排序好后b坐标,下标在第0位
    # print(c)
    # print(len(c))
    # print(len(Seeds))
    firstfilterseeds = []
    firstfilterseedpixelvalue = []
    for i in range(int((2/3)*len(c))):

        firstfilterseeds.append(copyseeds[c[i]])

    if len(firstfilterseeds)>3:
        for i in range(len(firstfilterseeds)):
            firstfilterseedpixelvalue.append(grayimg[firstfilterseeds[i][0]][firstfilterseeds[i][1]])

        d = sorted(enumerate(firstfilterseedpixelvalue), key=lambda firstfilterseedpixelvalue: firstfilterseedpixelvalue[1])  # x[1]是因为在enumerate(a)中，a数值在第1位
        e = [firstfilterseedpixelvalue[0] for firstfilterseedpixelvalue in d]  # 获取排序好后b坐标,下标在第0位

        mid = e[int(len(e) / 2)]
        q1 = e[int((len(e) - 1) * 1 / 4)]
        q3 = e[int((len(e) - 1) * 3 / 4)]
        midseed = firstfilterseeds[mid]
        q1seed = firstfilterseeds[q1]
        q3seed = firstfilterseeds[q3]
        # print(midseed,q1seed, q3seed)
        return midseed, q1seed, q3seed
    else:
        return 9999, 9999, 9999


def Calculateparameter(Seeds, img):
    Seedspixelvalue = []
    for i in range(len(Seeds)):
        Seedspixelvalue.append(img[Seeds[i][0], Seeds[i][1]])
    sampleMean = np.mean(Seedspixelvalue)#随机点的均值和方差
    sampleStd = np.std(Seedspixelvalue)
    return sampleMean, sampleStd


def Automaticgrow(Seeds, Originalimg):

    resultseed = []  # 存放增长区域选出的种子
    grayimg = cv2.cvtColor(Originalimg, cv2.COLOR_BGR2GRAY)
    directs = [(-1, -1), (0, -1), (1, -1), (1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0)]
    sampleMean, sampleStd = Calculateparameter(Seeds, grayimg)

    for i in range(len(Seeds)):
        visited = np.zeros(shape=(grayimg.shape), dtype=np.uint8)
        Seed = []#每一个随机点进行区域增长
        centerx, centery = Seeds.pop(0)[:2]
        Seed.append([centerx, centery])
        alternativesseed = []#存放区域增长的点，不包括初始点
        calculatealternativeseed = []#存放区域增长的点，包括初始点用来计算均值和方差，如果不包含初始点，初始化均值和方差都为0是不对的
        calculatealternativeseed.append([centerx, centery])
        seedmean1 = grayimg[centerx, centery]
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
                if (not visited[cur_x][cur_y]) and grayimg[cur_x][cur_y]>(sampleMean-1.8*sampleStd) and grayimg[cur_x][cur_y]<(sampleMean+1.8*sampleStd):
                    visited[cur_x][cur_y] = 1
                    Seed.append((cur_x, cur_y))
                    calculatealternativeseed.append([cur_x, cur_y])
                    alternativesseed.append([cur_x, cur_y])

            seedmean2, seedstd2 = Calculateparameter(calculatealternativeseed, grayimg)
            if math.fabs(seedmean2 - seedmean1) < 0.1 and seedstd2 > 8:
                break
            else:
                seedmean1 = seedmean2
        # print(alternativesseed)
        if len(alternativesseed)>3:

            mid, q1, q3 = Firstfilter(alternativesseed, Originalimg)
            if mid != 9999:
                resultseed.append(mid)
                resultseed.append(q1)
                resultseed.append(q3)

    return resultseed

def Save_Showimg(Resultgroundtruthimg, Originalimg):#根据真值图绘制分类结果图
    resultimg = np.zeros(Originalimg.shape, dtype=np.uint8)
    for i in range(0, Resultgroundtruthimg.shape[0]):
        for j in range(0, Resultgroundtruthimg.shape[1]):
            if Resultgroundtruthimg[i][j] == 1:
                resultimg[i][j] = (254, 0, 0)
            if Resultgroundtruthimg[i][j] == 2:
                resultimg[i][j] = (0, 255, 0)
            if Resultgroundtruthimg[i][j] == 3:
                resultimg[i][j] = (0, 0, 255)
            if Resultgroundtruthimg[i][j] == 4:
                resultimg[i][j] = (0, 139, 1)
            if Resultgroundtruthimg[i][j] == 5:
                resultimg[i][j] = (255, 255, 0)
            if Resultgroundtruthimg[i][j] == 6:
                resultimg[i][j] = (254, 0, 255)
            if Resultgroundtruthimg[i][j] == 7:
                resultimg[i][j] = (9, 218, 249)
            if Resultgroundtruthimg[i][j] == 8:
                resultimg[i][j] = (239, 32, 160)
            if Resultgroundtruthimg[i][j] == 9:
                resultimg[i][j] = (96, 48, 176)
    cv2.imwrite("D:\\WorkData\\resultimg0.png", resultimg)
    cv2.imshow("resultimg", resultimg)
    cv2.waitKey(0)



def Outputgroungtruthmap(Direction1, Direction2, Direction3, Direction4, Direction5, Direction6, Direction7, Direction8, Direction9, Originalimg):
    feature = []
    label = []
    for i in range(1, 10):
        for j in range(len(locals()['Direction{0}'.format(i)])):
            x = locals()['Direction{0}'.format(i)][j][0]
            y = locals()['Direction{0}'.format(i)][j][1]
            feature.append([Originalimg[x][y][0], Originalimg[x][y][1], Originalimg[x][y][2]])
            label.append(i)
    feature = np.asarray(feature)
    label = np.asarray(label)

    svc = SVC(C=1, degree=3, kernel='rbf', gamma=0.01, probability=True)
    svc.fit(feature, label)
    resultgroundtruthimg = np.zeros((Originalimg.shape[0],Originalimg.shape[1]), dtype=np.uint8)
    img_reshape = Originalimg.reshape([Originalimg.shape[0] * Originalimg.shape[1], Originalimg.shape[2]])
    for i in range(len(img_reshape)):
        predict = svc.predict([img_reshape[i]])
        resultgroundtruthimg[int(i / Originalimg.shape[1])][i % Originalimg.shape[1]] = predict
    # cv2.imwrite(readpath + str("oversamplresult_groundtruth.bmp"), resultgroundtruthimg)
    Save_Showimg(resultgroundtruthimg, Originalimg)
    return resultgroundtruthimg


def Showchoseseed(Originalimg, Seeds, Classtype):#根据每次迭代绘制所选种子分布图，种子颜色与colormodel.txt对应
    if Classtype == 1:
        for j in range(len(Seeds)):
            groundx = Seeds[j][0]
            groundy = Seeds[j][1]
            Originalimg[groundx][groundy] = (254, 0, 0)
    if Classtype == 2:
        for j in range(len(Seeds)):
            groundx = Seeds[j][0]
            groundy = Seeds[j][1]
            Originalimg[groundx][groundy] = (0, 255, 0)
    if Classtype == 3:
        for j in range(len(Seeds)):
            groundx = Seeds[j][0]
            groundy = Seeds[j][1]
            Originalimg[groundx][groundy] = (0, 0, 255)
    if Classtype == 4:
        for j in range(len(Seeds)):
            groundx = Seeds[j][0]
            groundy = Seeds[j][1]
            Originalimg[groundx][groundy] = (0, 139, 1)
    if Classtype == 5:
        for j in range(len(Seeds)):
            groundx = Seeds[j][0]
            groundy = Seeds[j][1]
            Originalimg[groundx][groundy] = (255, 255, 0)
    if Classtype == 6:
        for j in range(len(Seeds)):
            groundx = Seeds[j][0]
            groundy = Seeds[j][1]
            Originalimg[groundx][groundy] = (254, 0, 255)
    if Classtype == 7:
        for j in range(len(Seeds)):
            groundx = Seeds[j][0]
            groundy = Seeds[j][1]
            Originalimg[groundx][groundy] = (9, 218, 249)
    if Classtype == 8:
        for j in range(len(Seeds)):
            groundx = Seeds[j][0]
            groundy = Seeds[j][1]
            Originalimg[groundx][groundy] = (239, 32, 160)
    if Classtype == 9:
        for j in range(len(Seeds)):
            groundx = Seeds[j][0]
            groundy = Seeds[j][1]
            Originalimg[groundx][groundy] = (96, 48, 176)
    return Originalimg

def Imgsave_show(Img, Path):
    cv2.imwrite(Path, Img)
    cv2.imshow("showimg", Img)
    cv2.waitKey(0)

def Addtoseed(Beforeseeds, Growseeds, Afterseeds, Originalimg):
    for j in range(len(Beforeseeds)):
        Afterseeds.append(Beforeseeds[j])
    Addseeds = Automaticgrow(Growseeds, Originalimg)
    for m in range(len(Addseeds)):
        Afterseeds.append(Addseeds[m])
    print(Afterseeds)
    return Addseeds, Afterseeds

def CalculateMatch(Mbeforegroungtruthmap, Maftergroundtruthmap, Mcount1, Mcount2, Mcount3, Mcount4, Mcount5, Mcount6, Mcount7, Mcount8, Mcount9):#计算每类是否达到标准，在下一次不必增长
    for i in range(Mbeforegroungtruthmap.shape[0]):
        for j in range(Mbeforegroungtruthmap.shape[1]):
            if Mbeforegroungtruthmap[i][j] == 1 and Maftergroundtruthmap[i][j] == 1:
                Mcount1 = Mcount1 + 1
            if Mbeforegroungtruthmap[i][j] == 2 and Maftergroundtruthmap[i][j] == 2:
                Mcount1 = Mcount1 + 1
            if Mbeforegroungtruthmap[i][j] == 3 and Maftergroundtruthmap[i][j] == 3:
                Mcount1 = Mcount1 + 1
            if Mbeforegroungtruthmap[i][j] == 4 and Maftergroundtruthmap[i][j] == 4:
                Mcount1 = Mcount1 + 1
            if Mbeforegroungtruthmap[i][j] == 5 and Maftergroundtruthmap[i][j] == 5:
                Mcount1 = Mcount1 + 1
            if Mbeforegroungtruthmap[i][j] == 6 and Maftergroundtruthmap[i][j] == 6:
                Mcount1 = Mcount1 + 1
            if Mbeforegroungtruthmap[i][j] == 7 and Maftergroundtruthmap[i][j] == 7:
                Mcount1 = Mcount1 + 1
            if Mbeforegroungtruthmap[i][j] == 8 and Maftergroundtruthmap[i][j] == 8:
                Mcount1 = Mcount1 + 1
            if Mbeforegroungtruthmap[i][j] == 9 and Maftergroundtruthmap[i][j] == 9:
                Mcount1 = Mcount1 + 1
    Mmatch = []
    for i in range(1, 10):
        Mmatch.append(locals()['Mcount{0}'.format(i)] / (Mbeforegroungtruthmap.shape[0] * Mbeforegroungtruthmap.shape[1]))
    return Mmatch

if __name__ == '__main__':

    img = cv2.imread("D:\\WorkData\\SampleTest1.1\\Data\\paviaU\\paviaU(60,27,17).tif")
    grayimg = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    readpath = "D:\\WorkData\\SampleTest1.1\\Experiment_1\\result\\"
    M0directgroup1,M0directgroup2,M0directgroup3,M0directgroup4,M0directgroup5,M0directgroup6,M0directgroup7,M0directgroup8,M0directgroup9 = [[] for x in range(9)]#放坐标[x,y]
    with open('D:\\WorkData\\train.txt', 'r') as train:
        for i in range(1, 10):
            for j in range(1, len(open('D:\\WorkData\\train.txt').readlines())+1):
                lindata = linecache.getline('D:\\WorkData\\train.txt', j)
                if int(lindata.split(',')[0]) == i:
                    locals()['M0directgroup{0}'.format(i)].append([int(lindata.split(',')[1]), int(lindata.split(',')[2])])


    M0groungtruthmap = Outputgroungtruthmap(M0directgroup1, M0directgroup2, M0directgroup3, M0directgroup4, M0directgroup5, M0directgroup6, M0directgroup7, M0directgroup8, M0directgroup9, img)
    cv2.imwrite("D:\\WorkData\\groundtruthmap0.png", M0groungtruthmap)
    groundtruthimg0 = img.copy()
    for i in range(1, 10):
        groundtruthimg0 = Showchoseseed(groundtruthimg0, locals()['M0directgroup{0}'.format(i)], i)
    Imgsave_show(groundtruthimg0, "D:\\WorkData\\seedimg0.png")


    M1directgroup1, M1directgroup2, M1directgroup3, M1directgroup4, M1directgroup5, M1directgroup6, M1directgroup7, M1directgroup8, M1directgroup9 = [[] for x in range(9)]#放坐标[x,y]
    M0_1alterchosedirectgroup1,M0_1alterchosedirectgroup2,M0_1alterchosedirectgroup3,M0_1alterchosedirectgroup4,M0_1alterchosedirectgroup5,M0_1alterchosedirectgroup6,M0_1alterchosedirectgroup7,M0_1alterchosedirectgroup8,M0_1alterchosedirectgroup9 = [[] for x in range(9)]
    groundtruthimg1 = np.zeros(grayimg.shape, np.uint8)
    for i in range(1, 10):
        locals()['M0_1alterchosedirectgroup{0}'.format(i)], locals()['M1directgroup{0}'.format(i)] = Addtoseed(locals()['M0directgroup{0}'.format(i)], locals()['M0directgroup{0}'.format(i)], locals()['M1directgroup{0}'.format(i)], img)

    groundtruthimg1 = img.copy()
    for i in range(1, 10):
        groundtruthimg1 = Showchoseseed(groundtruthimg1, locals()['M1directgroup{0}'.format(i)], i)
    Imgsave_show(groundtruthimg1, "D:\\WorkData\\seedimg1.png")

    M1groungtruthmap = Outputgroungtruthmap(M1directgroup1, M1directgroup2, M1directgroup3, M1directgroup4, M1directgroup5, M1directgroup6, M1directgroup7, M1directgroup8, M1directgroup9, img)
    cv2.imwrite("D:\\WorkData\\groundtruthmap1.png", M1groungtruthmap)



    M2directgroup1, M2directgroup2, M2directgroup3, M2directgroup4, M2directgroup5, M2directgroup6, M2directgroup7, M2directgroup8, M2directgroup9 = [[] for x in range(9)]#放坐标[x,y]
    M1_2alterchosedirectgroup1,M1_2alterchosedirectgroup2,M1_2alterchosedirectgroup3,M1_2alterchosedirectgroup4,M1_2alterchosedirectgroup5,M1_2alterchosedirectgroup6,M1_2alterchosedirectgroup7,M1_2alterchosedirectgroup8,M1_2alterchosedirectgroup9 = [[] for x in range(9)]
    for i in range(1, 10):
        locals()['M1_2alterchosedirectgroup{0}'.format(i)], locals()['M2directgroup{0}'.format(i)] = Addtoseed(locals()['M1directgroup{0}'.format(i)], locals()['M0_1alterchosedirectgroup{0}'.format(i)], locals()['M2directgroup{0}'.format(i)], img)
    M2groungtruthmap = Outputgroungtruthmap(M2directgroup1, M2directgroup2, M2directgroup3, M2directgroup4, M2directgroup5, M2directgroup6, M2directgroup7, M2directgroup8, M2directgroup9, img)
    cv2.imwrite("D:\\WorkData\\groundtruthmap2.png", M2groungtruthmap)

    groundtruthimg2 = img.copy()
    for i in range(1, 10):
        groundtruthimg2 = Showchoseseed(groundtruthimg2, locals()['M2directgroup{0}'.format(i)], i)
    Imgsave_show(groundtruthimg2, "D:\\WorkData\\seedimg2.png")


    Flags = []
    M0_1count1, M0_1count2, M0_1count3, M0_1count4, M0_1count5, M0_1count6, M0_1count7, M0_1count8, M0_1count9 = 0,0,0,0,0,0,0,0,0
    M1_2count1, M1_2count2, M1_2count3, M1_2count4, M1_2count5, M1_2count6, M1_2count7, M1_2count8, M1_2count9 = 0,0,0,0,0,0,0,0,0
    M0_1match = CalculateMatch(M0groungtruthmap, M1groungtruthmap, M0_1count1, M0_1count2, M0_1count3, M0_1count4, M0_1count5, M0_1count6, M0_1count7, M0_1count8, M0_1count9)

    M1_2match = CalculateMatch(M1groungtruthmap, M2groungtruthmap, M1_2count1, M1_2count2, M1_2count3, M1_2count4, M1_2count5, M1_2count6, M1_2count7, M1_2count8, M1_2count9)


    Mdivmatch = []
    for i in range(9):
        Mdivmatch.append(math.fabs(M0_1match[i] - M1_2match[i]))
    for i in range(9):
        if Mdivmatch[i]<0.003:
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
                locals()['M1_2alterchosedirectgroup{0}'.format(i+1)] = Automaticgrow(locals()['M0_1alterchosedirectgroup{0}'.format(i+1)], img)
                for j in range(len(locals()['M1_2alterchosedirectgroup{0}'.format(i+1)])):
                    locals()['M2directgroup{0}'.format(i+1)].append(locals()['M1_2alterchosedirectgroup{0}'.format(i+1)][j])
                print(locals()['M2directgroup{0}'.format(i+1)])
            else:
                print(locals()['M2directgroup{0}'.format(i + 1)])


        M2groungtruthmap = Outputgroungtruthmap(M2directgroup1, M2directgroup2, M2directgroup3, M2directgroup4, M2directgroup5, M2directgroup6, M2directgroup7, M2directgroup8, M2directgroup9, img)
        cv2.imwrite("D:\\WorkData\\groundtruthmap3.png", M2groungtruthmap)
        groundtruthimg2 = img.copy()
        for i in range(1, 10):
            groundtruthimg2 = Showchoseseed(groundtruthimg2, locals()['M2directgroup{0}'.format(i)], i)
        Imgsave_show(groundtruthimg2, "D:\\WorkData\\seedimg2.png")

        M1_2count1, M1_2count2, M1_2count3, M1_2count4, M1_2count5, M1_2count6, M1_2count7, M1_2count8, M1_2count9 = 0,0,0,0,0,0,0,0,0
        M1_2match = CalculateMatch(M1groungtruthmap, M2groungtruthmap, M1_2count1, M1_2count2, M1_2count3, M1_2count4,M1_2count5, M1_2count6, M1_2count7, M1_2count8, M1_2count9)


        Mdivmatch = []
        for i in range(9):
            Mdivmatch.append(math.fabs(M0_1match[i] - M1_2match[i]))
        for i in range(9):
            if Mdivmatch[i] < 0.003:
                Flags[i] = 1
            else:
                Flags[i] = 0
        print(Flags)