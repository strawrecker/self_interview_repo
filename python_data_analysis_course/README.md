# Python 数据分析入门课

这是一门面向零基础同学的 Python 数据分析入门课程，使用 Jupyter Notebook 编写。课程内容包括 Python 简单语法、`print`、列表和字典、NumPy、Pandas、Matplotlib、scikit-learn，以及一个综合小项目。

## 目录

- `notebooks/00_course_overview.ipynb`：课程导览与环境检查
- `notebooks/01_python_basics.ipynb`：Python 基础、print、变量、数字、字符串
- `notebooks/02_data_structures_flow.ipynb`：列表、字典、条件、循环、函数
- `notebooks/03_numpy_intro.ipynb`：NumPy 数组和向量化计算
- `notebooks/04_pandas_intro.ipynb`：Pandas 表格数据分析
- `notebooks/04_5_file_io_and_cleaning.ipynb`：文件读写、数据清洗与缺失值补全
- `notebooks/05_matplotlib_intro.ipynb`：Matplotlib 数据可视化
- `notebooks/06_sklearn_intro.ipynb`：scikit-learn 机器学习入门
- `notebooks/07_mini_project.ipynb`：综合项目

## 使用方法

在本目录下安装依赖：

```bash
pip install -r requirements.txt
```

启动 Jupyter：

```bash
jupyter notebook
```

然后按顺序打开 `notebooks` 文件夹里的课程。

## 数据

示例数据位于 `data/students.csv`、`data/students_dirty.csv`，并尽量自动生成 `data/students.xlsx` 与 `data/students_scores.mat`。所有 notebook 都使用相对路径读取数据，因此建议从 `notebooks` 目录中直接打开课程文件运行。
