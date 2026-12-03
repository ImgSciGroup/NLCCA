import cv2
import numpy as np
import random
from sklearn import svm
gtimg = cv2.imread("D:\\Firstwork_2022_9\\AutomaticAreagrow\\data\\India_pines\\Indian_pines_gt.bmp")
resultimg = np.zeros(gtimg.shape, dtype=np.uint8)
for i in range(0, gtimg.shape[0]):
    for j in range(0, gtimg.shape[1]):
        if gtimg[i][j][0] == 1:
            resultimg[i][j] = (191, 0, 0)
        if gtimg[i][j][0] == 2:
            resultimg[i][j] = (255, 0, 0)
        if gtimg[i][j][0] == 3:
            resultimg[i][j] = (255, 64, 0)
        if gtimg[i][j][0] == 4:
            resultimg[i][j] = (255, 128, 0)
        if gtimg[i][j][0] == 5:
            resultimg[i][j] = (255, 191, 0)
        if gtimg[i][j][0] == 6:
            resultimg[i][j] = (255, 255, 0)
        if gtimg[i][j][0] == 7:
            resultimg[i][j] = (191, 255, 64)
        if gtimg[i][j][0] == 8:
            resultimg[i][j] = (128, 255, 128)
        if gtimg[i][j][0] == 9:
            resultimg[i][j] = (64, 255, 191)
        if gtimg[i][j][0] == 10:
            resultimg[i][j] = (0, 255, 255)
        if gtimg[i][j][0] == 11:
            resultimg[i][j] = (0, 191, 255)
        if gtimg[i][j][0] == 12:
            resultimg[i][j] = (0, 128, 255)
        if gtimg[i][j][0] == 13:
            resultimg[i][j] = (0, 64, 255)
        if gtimg[i][j][0] == 14:
            resultimg[i][j] = (0, 0, 255)
        if gtimg[i][j][0] == 15:
            resultimg[i][j] = (0, 0, 191)
        if gtimg[i][j][0] == 16:
            resultimg[i][j] = (0, 0, 128)


cv2.imwrite("D:\\Firstwork_2022_9\\AutomaticAreagrow\\data\\India_pines\\Indian_pines_gtcolor.bmp", resultimg)
    # cv2.imshow("resultimg", resultimg)
    # cv2.waitKey(0)


















