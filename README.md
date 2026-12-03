# NLCCA

遥感影像分类实验代码，使用种子样本、区域生长和支持向量机（SVM）生成分类图。

- `main.py`：ZH3 影像分类实验入口。
- `Adaptive/`：区域生长、分类和纹理特征提取的实验脚本。
- `Sampling_method.py` 和 `Evaluation.py`：抽样方法和分类评估。

## 运行主实验

```bash
python -m pip install numpy opencv-python scikit-learn
```

准备影像和种子样本文件 `zh3train.txt`。每行按 `类别,行坐标,列坐标` 写入，示例使用类别 1 至 7。把 `main.py` 中的影像、样本和输出路径改为本机路径，再在仓库根目录运行 `python main.py`。脚本会弹出结果窗口，按任意键继续。

源码包未包含数据集。评估与纹理脚本还可能需要 Matplotlib、Pillow 和 scikit-image，具体以脚本导入为准。
