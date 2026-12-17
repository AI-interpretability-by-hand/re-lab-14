# 14 · Train a sparse autoencoder

**训练一个稀疏自编码器**

[教材 · Read the chapter](https://ai-interpretability-by-hand.chris02.chatgpt.site/#14) · Python 3.12 · Standard library · 标准库

把上一章的五边形擦掉，只留下文件在平面上的坐标。怎样用少量方向重建一个点？

Erase the pentagon from the previous chapter and keep the coordinates of each document. How can a model reconstruct a point using a small number of directions?

## 练习 · Exercise

打开 `lab.py`，找到 `# TODO f`。对每个字典向量做点积、加相应偏置，再过 ReLU。 将 `todo("f")` 替换为你的表达式。

Find `# TODO f` in `lab.py`. Take each dictionary dot product, add its bias, then apply ReLU. Replace `todo("f")` with your expression.

## 运行 · Run

从本仓库的根目录运行。练习起点会显示 `NotImplementedError`，补全代码后即可计算并测试。

Run inside this repository. The starter raises `NotImplementedError` until you fill in the marked expression.

```bash
uv sync --locked
uv run --locked python lab.py
uv run --locked python -m unittest -v
```

## 改一个条件 · Change one factor

比较完整编码与仅保留最大激活的重建误差。

Compare full reconstruction error with the top-one version.

## 版本 · Revisions

Git 练习仓用 `start` 和 `solution` 两个标签。导入器已建立 `student` 分支。比较时可以留在当前分支。若用 ZIP 解压，请直接比较两个版本里的 `lab.py`。

Git users can inspect the two tags while staying on their current branch. The importer starts you on `student`. For ZIP snapshots, compare `lab.py` in each version.

```bash
git diff start solution -- lab.py
git diff solution -- lab.py
```
