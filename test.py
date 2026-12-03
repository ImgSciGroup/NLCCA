import cv2
import numpy as np
import Get_glcm
img = cv2.imread("D:\\Firstwork_2022_9\\AutomaticAreagrow\\data\\KSC\\ksc(17,27,52).tif")
gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
# #
# gray_img = np.array(gray_img)
# gray_img = np.uint8(255.0 * (gray_img - np.min(gray_img)) / (np.max(gray_img) - np.min(gray_img)))  # normalization归一化
# glcm = Get_glcm.calcu_glcm(gray_img, 0, 255, 32, 7, [2], [0])
# for i in range(glcm.shape[2]):
#     for j in range(glcm.shape[3]):
#         glcm_cut = glcm[:, :, i, j, :, :]
#
#
# glcmimg = Get_glcm.calcu_glcm_entropy(glcm_cut, 32)
# glcmimg = np.uint8(255.0 * (glcmimg - np.min(glcmimg)) / (np.max(glcmimg) - np.min(glcmimg)))
# cv2.imwrite("D:\\Firstwork_2022_9\\AutomaticAreagrow\\data\\Glcm\\india_pines_entropy.tif",glcmimg)
gaussiaimg = cv2.GaussianBlur(gray_img, ksize=(3,3), sigmaX=1, sigmaY=1)
cv2.imwrite("D:\\Firstwork_2022_9\\AutomaticAreagrow\\data\\Glcm\\kscgaussia.tif",gaussiaimg)

