from __future__ import annotations

import csv
import json
from pathlib import Path
from textwrap import dedent

try:
    from scipy.io import savemat
except Exception:
    savemat = None


ROOT = Path(__file__).resolve().parent
COURSE_DIR = ROOT / "python_data_analysis_course"
NOTEBOOK_DIR = COURSE_DIR / "notebooks"
DATA_DIR = COURSE_DIR / "data"


def md(source: str) -> dict:
    return {
        "cell_type": "markdown",
        "metadata": {},
        "source": dedent(source).strip().splitlines(keepends=True),
    }


def code(source: str) -> dict:
    return {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": dedent(source).strip().splitlines(keepends=True),
    }


def notebook(cells: list[dict]) -> dict:
    return {
        "cells": cells,
        "metadata": {
            "kernelspec": {
                "display_name": "Python 3",
                "language": "python",
                "name": "python3",
            },
            "language_info": {
                "codemirror_mode": {"name": "ipython", "version": 3},
                "file_extension": ".py",
                "mimetype": "text/x-python",
                "name": "python",
                "nbconvert_exporter": "python",
                "pygments_lexer": "ipython3",
                "version": "3.10",
            },
        },
        "nbformat": 4,
        "nbformat_minor": 5,
    }


def write_notebook(name: str, cells: list[dict]) -> None:
    path = NOTEBOOK_DIR / name
    path.write_text(
        json.dumps(notebook(cells), ensure_ascii=False, indent=2),
        encoding="utf-8",
    )


def write_text(path: Path, content: str) -> None:
    path.write_text(content.strip() + "\n", encoding="utf-8")


def block(text: str) -> str:
    lines = text.strip().splitlines()
    while lines and not lines[0].strip():
        lines.pop(0)
    indents = [
        len(line) - len(line.lstrip())
        for line in lines
        if line.strip()
    ]
    indent = min(indents) if indents else 0
    return "\n".join(line[indent:] for line in lines)


def write_student_data() -> None:
    rows = [
        ["name", "gender", "city", "hours_studied", "attendance_rate", "python_score", "math_score", "passed"],
        ["小王", "女", "北京", 12, 0.96, 88, 91, 1],
        ["小李", "男", "上海", 7, 0.82, 73, 78, 1],
        ["小陈", "女", "广州", 3, 0.60, 52, 61, 0],
        ["小赵", "男", "深圳", 10, 0.91, 84, 86, 1],
        ["小周", "女", "杭州", 5, 0.76, 66, 70, 1],
        ["小吴", "男", "成都", 2, 0.55, 45, 58, 0],
        ["小郑", "女", "南京", 9, 0.88, 79, 83, 1],
        ["小孙", "男", "武汉", 4, 0.69, 61, 65, 0],
        ["小胡", "女", "西安", 11, 0.94, 90, 88, 1],
        ["小朱", "男", "重庆", 6, 0.80, 70, 73, 1],
        ["小林", "女", "苏州", 1, 0.50, 39, 49, 0],
        ["小何", "男", "天津", 8, 0.86, 76, 80, 1],
        ["小高", "女", "青岛", 13, 0.98, 94, 93, 1],
        ["小马", "男", "长沙", 3, 0.63, 56, 59, 0],
        ["小许", "女", "厦门", 6, 0.78, 68, 72, 1],
        ["小郭", "男", "郑州", 4, 0.67, 59, 64, 0],
        ["小唐", "女", "宁波", 10, 0.92, 85, 87, 1],
        ["小梁", "男", "济南", 5, 0.74, 64, 69, 1],
        ["小宋", "女", "合肥", 2, 0.58, 48, 54, 0],
        ["小谢", "男", "福州", 9, 0.89, 81, 84, 1],
        ["小罗", "女", "南昌", 7, 0.83, 74, 79, 1],
        ["小彭", "男", "昆明", 1, 0.52, 42, 50, 0],
        ["小董", "女", "无锡", 12, 0.95, 89, 90, 1],
        ["小袁", "男", "哈尔滨", 6, 0.77, 67, 71, 1],
    ]
    path = DATA_DIR / "students.csv"
    with path.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.writer(f)
        writer.writerows(rows)


def write_dirty_student_data() -> None:
    rows = [
        ["name", "gender", "city", "hours_studied", "attendance_rate", "python_score", "math_score", "passed"],
        ["小王", "女", "北京", "12", "0.96", "88", "91", "1"],
        ["小李", "男", "上海", "7", "0.82", "73", "78", "1"],
        ["小陈", "女", "广州", "", "0.60", "52", "61", "0"],
        ["小赵", "男", "深圳", "10", "", "84", "86", "1"],
        ["小周", "女", "杭州", "5", "0.76", "66", "", "1"],
        ["小吴", "男", "成都", "2", "0.55", "45", "58", "0"],
        ["小吴", "男", "成都", "2", "0.55", "45", "58", "0"],
        ["小郑", "女", "南京", "9", "0.88", "79", "83", "1"],
        ["小孙", "男", "武汉", "-1", "0.69", "61", "65", "0"],
        ["小胡", "女", "西安", "11", "0.94", "190", "88", "1"],
        ["小朱", "男", "重庆", "6", "0.80", "70", "73", "1"],
        ["小林", "女", "苏州", "1", "0.50", "39", "49", "0"],
        ["小何", "男", "天津", "8", "缺失", "76", "80", "1"],
        ["小高", "女", "青岛", "13", "0.98", "94", "93", "1"],
    ]
    path = DATA_DIR / "students_dirty.csv"
    with path.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.writer(f)
        writer.writerows(rows)


def write_excel_and_mat_samples() -> None:
    try:
        import pandas as pd
    except Exception:
        return

    csv_path = DATA_DIR / "students.csv"
    if not csv_path.exists():
        return

    df = pd.read_csv(csv_path)
    try:
        df.to_excel(DATA_DIR / "students.xlsx", index=False)
    except Exception:
        pass

    if savemat is not None:
        try:
            savemat(
                str(DATA_DIR / "students_scores.mat"),
                {
                    "hours_studied": df["hours_studied"].to_numpy(),
                    "python_score": df["python_score"].to_numpy(),
                    "math_score": df["math_score"].to_numpy(),
                    "passed": df["passed"].to_numpy(),
                },
            )
        except Exception:
            pass


def nb00() -> list[dict]:
    return [
        md(
            """
            # 00 课程导览：从零开始学 Python 数据分析

            这门课面向从来没有系统学过 Python 的同学。目标不是背语法，而是能用 Python 完成一个小型数据分析流程：

            1. 会运行 Jupyter Notebook。
            2. 会写基础 Python：变量、`print`、列表、循环、函数。
            3. 会用 NumPy 做数组计算。
            4. 会用 Pandas 读取和整理表格数据。
            5. 会处理常见文件格式，并完成基础数据清洗与补全。
            6. 会用 Matplotlib 画基础图表。
            7. 会用 scikit-learn 训练一个入门机器学习模型。

            每一章都包含：解释、可运行代码、观察任务和小练习。
            """
        ),
        md(
            """
            ## 如何学习

            推荐学习顺序：

            - `00_course_overview.ipynb`：课程导览和环境检查。
            - `01_python_basics.ipynb`：`print`、变量、数字、字符串。
            - `02_data_structures_flow.ipynb`：列表、字典、条件、循环、函数。
            - `03_numpy_intro.ipynb`：NumPy 数组和向量化计算。
            - `04_pandas_intro.ipynb`：Pandas 表格数据分析。
            - `04_5_file_io_and_cleaning.ipynb`：文件读写、数据清洗与缺失值补全。
            - `05_matplotlib_intro.ipynb`：Matplotlib 可视化。
            - `06_sklearn_intro.ipynb`：scikit-learn 机器学习入门。
            - `07_mini_project.ipynb`：综合项目。
            """
        ),
        code(
            """
            print("欢迎来到 Python 数据分析入门课！")
            print("如果你能看到这两行输出，说明 Notebook 可以正常运行。")
            """
        ),
        md(
            """
            ## 检查常用库

            如果下面代码运行不报错，说明课程要用的核心库已经可用。
            """
        ),
        code(
            """
            import sys
            from importlib.metadata import version
            import numpy as np
            import pandas as pd

            print("Python:", sys.version.split()[0])
            print("NumPy:", np.__version__)
            print("Pandas:", pd.__version__)
            print("Matplotlib:", version("matplotlib"))
            print("scikit-learn:", version("scikit-learn"))
            """
        ),
        md(
            """
            ## 如果缺少依赖

            可以在终端里进入本课程目录，然后运行：

            ```bash
            pip install -r requirements.txt
            ```

            如果你使用 Anaconda，也可以在 Anaconda Prompt 中运行。
            """
        ),
    ]


def nb01() -> list[dict]:
    return [
        md(
            """
            # 01 Python 基础：print、变量、数字和字符串

            本章目标：

            - 会用 `print()` 输出内容。
            - 理解变量是“给数据起名字”。
            - 会使用整数、浮点数、字符串。
            - 会进行简单运算和字符串拼接。
            """
        ),
        md("## 1. `print()`：把结果显示出来"),
        code(
            """
            print("Hello Python!")
            print("数据分析从这里开始。")
            print(1 + 2 + 3)
            """
        ),
        md("## 2. 变量：给数据起一个名字"),
        code(
            """
            name = "小王"
            age = 20
            score = 88.5

            print(name)
            print(age)
            print(score)
            """
        ),
        md("变量名建议使用英文和下划线，并且让名字有意义。"),
        code(
            """
            hours_studied = 12
            attendance_rate = 0.96
            final_score = 88

            print("学习小时数:", hours_studied)
            print("出勤率:", attendance_rate)
            print("最终成绩:", final_score)
            """
        ),
        md("## 3. 数字运算"),
        code(
            """
            a = 10
            b = 3

            print("加法:", a + b)
            print("减法:", a - b)
            print("乘法:", a * b)
            print("除法:", a / b)
            print("整除:", a // b)
            print("取余:", a % b)
            print("乘方:", a ** b)
            """
        ),
        md("## 4. 字符串"),
        code(
            """
            course = "Python 数据分析"
            message = "欢迎学习 " + course
            print(message)

            name = "小王"
            score = 88
            print(f"{name} 的成绩是 {score} 分")
            """
        ),
        md("## 5. 查看数据类型"),
        code(
            """
            print(type(123))
            print(type(3.14))
            print(type("hello"))
            print(type(True))
            """
        ),
        md(
            """
            ## 小练习

            修改下面的变量，输出一句自己的自我介绍。
            """
        ),
        code(
            """
            my_name = "请改成你的名字"
            my_goal = "学会数据分析"

            print(f"大家好，我是{my_name}，我的目标是{my_goal}。")
            """
        ),
    ]


def nb02() -> list[dict]:
    return [
        md(
            """
            # 02 数据结构与流程控制：列表、字典、条件、循环、函数

            本章目标：

            - 会用列表保存一组数据。
            - 会用字典保存“字段名 -> 值”的数据。
            - 会写 `if` 判断和 `for` 循环。
            - 会写简单函数，把重复逻辑封装起来。
            """
        ),
        md("## 1. 列表：保存一组数据"),
        code(
            """
            scores = [88, 73, 52, 84, 66]

            print(scores)
            print("第一个成绩:", scores[0])
            print("最后一个成绩:", scores[-1])
            print("成绩个数:", len(scores))
            print("平均成绩:", sum(scores) / len(scores))
            """
        ),
        md("## 2. 列表的增删改查"),
        code(
            """
            names = ["小王", "小李", "小陈"]
            names.append("小赵")
            print(names)

            names[1] = "小李同学"
            print(names)

            removed = names.pop()
            print("被移除:", removed)
            print("剩下:", names)
            """
        ),
        md("## 3. 字典：保存一条结构化记录"),
        code(
            """
            student = {
                "name": "小王",
                "city": "北京",
                "hours_studied": 12,
                "python_score": 88,
            }

            print(student)
            print(student["name"])
            print(student["python_score"])
            """
        ),
        md("## 4. 条件判断"),
        code(
            """
            score = 73

            if score >= 85:
                print("优秀")
            elif score >= 60:
                print("通过")
            else:
                print("需要继续努力")
            """
        ),
        md("## 5. 循环：逐个处理数据"),
        code(
            """
            scores = [88, 73, 52, 84, 66]

            for score in scores:
                if score >= 60:
                    print(score, "通过")
                else:
                    print(score, "未通过")
            """
        ),
        md("## 6. 函数：把一段逻辑起名字"),
        code(
            """
            def judge_score(score):
                if score >= 85:
                    return "优秀"
                if score >= 60:
                    return "通过"
                return "需要继续努力"

            print(judge_score(92))
            print(judge_score(73))
            print(judge_score(45))
            """
        ),
        md("## 7. 列表推导式：生成新列表"),
        code(
            """
            scores = [88, 73, 52, 84, 66]
            passed_scores = [score for score in scores if score >= 60]

            print(passed_scores)
            """
        ),
        md("## 小练习\n\n给定一组成绩，计算通过人数和优秀人数。"),
        code(
            """
            scores = [88, 73, 52, 84, 66, 91, 45]

            pass_count = 0
            excellent_count = 0

            for score in scores:
                if score >= 60:
                    pass_count += 1
                if score >= 85:
                    excellent_count += 1

            print("通过人数:", pass_count)
            print("优秀人数:", excellent_count)
            """
        ),
    ]


def nb03() -> list[dict]:
    return [
        md(
            """
            # 03 NumPy 入门：数组和向量化计算

            NumPy 是 Python 数据分析的底层核心库。它最重要的对象是 `ndarray`，可以理解为“更适合做数学计算的列表”。

            本章目标：

            - 会创建 NumPy 数组。
            - 会做数组运算、筛选和统计。
            - 理解“向量化”：不用手写循环，也能批量计算。
            """
        ),
        code(
            """
            import numpy as np
            """
        ),
        md("## 1. 创建数组"),
        code(
            """
            scores = np.array([88, 73, 52, 84, 66])
            print(scores)
            print(type(scores))
            """
        ),
        md("## 2. 数组批量运算"),
        code(
            """
            scores = np.array([88, 73, 52, 84, 66])

            print(scores + 5)
            print(scores * 2)
            print(scores >= 60)
            """
        ),
        md("## 3. 统计函数"),
        code(
            """
            scores = np.array([88, 73, 52, 84, 66])

            print("平均值:", scores.mean())
            print("最大值:", scores.max())
            print("最小值:", scores.min())
            print("标准差:", scores.std())
            """
        ),
        md("## 4. 布尔筛选"),
        code(
            """
            scores = np.array([88, 73, 52, 84, 66])
            passed = scores[scores >= 60]

            print(passed)
            print("通过人数:", len(passed))
            """
        ),
        md("## 5. 二维数组"),
        code(
            """
            data = np.array([
                [12, 0.96, 88],
                [7, 0.82, 73],
                [3, 0.60, 52],
            ])

            print(data)
            print("形状:", data.shape)
            print("第一行:", data[0])
            print("第三列:", data[:, 2])
            """
        ),
        md("## 6. 生成常用数组"),
        code(
            """
            print(np.arange(0, 10, 2))
            print(np.linspace(0, 1, 5))
            print(np.zeros(3))
            print(np.ones((2, 3)))
            """
        ),
        md("## 小练习\n\n把成绩整体加 3 分，但最高不能超过 100 分。"),
        code(
            """
            scores = np.array([98, 73, 52, 84, 66])
            new_scores = np.minimum(scores + 3, 100)
            print(new_scores)
            """
        ),
    ]


def nb04() -> list[dict]:
    return [
        md(
            """
            # 04 Pandas 入门：表格数据读取、筛选、分组

            Pandas 是数据分析最常用的表格处理库。它有两个核心对象：

            - `Series`：一列数据。
            - `DataFrame`：一张表。
            """
        ),
        code(
            """
            import pandas as pd
            """
        ),
        md("## 1. 读取 CSV 文件"),
        code(
            """
            df = pd.read_csv("../data/students.csv")
            df.head()
            """
        ),
        md("## 2. 查看数据基本信息"),
        code(
            """
            print("行列数:", df.shape)
            print("列名:", df.columns.tolist())
            df.info()
            """
        ),
        md("## 3. 描述性统计"),
        code(
            """
            df.describe()
            """
        ),
        md("## 4. 选择列和筛选行"),
        code(
            """
            print(df["python_score"].head())

            passed = df[df["passed"] == 1]
            passed.head()
            """
        ),
        md("## 5. 新增列"),
        code(
            """
            df["average_score"] = (df["python_score"] + df["math_score"]) / 2
            df[["name", "python_score", "math_score", "average_score"]].head()
            """
        ),
        md("## 6. 排序"),
        code(
            """
            df.sort_values("average_score", ascending=False).head(10)
            """
        ),
        md("## 7. 分组统计"),
        code(
            """
            city_stats = df.groupby("city")[["python_score", "math_score", "hours_studied"]].mean()
            city_stats.head()
            """
        ),
        md("## 8. 缺失值检查"),
        code(
            """
            df.isna().sum()
            """
        ),
        md("## 小练习\n\n找出学习时间不少于 8 小时，并且 Python 成绩大于 80 分的同学。"),
        code(
            """
            result = df[(df["hours_studied"] >= 8) & (df["python_score"] > 80)]
            result[["name", "hours_studied", "python_score"]]
            """
        ),
    ]


def nb045() -> list[dict]:
    return [
        md(
            """
            # 04.5 文件读写、数据清洗与缺失值补全

            真正的数据分析通常不会直接拿到干净的数据。更常见的情况是：

            - 文件格式很多：CSV、Excel、MAT。
            - 某些值缺失。
            - 某些行重复。
            - 某些列本来是数字，但被读成了字符串。
            - 某些值明显异常，比如学习时间是负数、成绩大于 100。

            这一章我们就专门练这些“真实世界里的麻烦”。
            """
        ),
        code(
            """
            import pandas as pd
            import numpy as np
            """
        ),
        md("## 1. 读取 CSV 文件"),
        code(
            """
            df_csv = pd.read_csv("../data/students.csv")
            df_csv.head()
            """
        ),
        md("## 2. 读取 Excel 文件"),
        code(
            """
            try:
                df_excel = pd.read_excel("../data/students.xlsx")
                display(df_excel.head())
            except Exception as e:
                print("当前环境暂时无法读取 Excel：", e)
                print("通常安装 openpyxl 后即可读取 xlsx 文件。")
            """
        ),
        md("## 3. 读取 MAT 文件"),
        code(
            """
            try:
                from scipy.io import loadmat
                mat_data = loadmat("../data/students_scores.mat")
                print(mat_data.keys())
                print("python_score 前 5 个值:", mat_data["python_score"][:5].ravel())
            except Exception as e:
                print("当前环境暂时无法读取 MAT：", e)
                print("通常安装 scipy 后即可读取 mat 文件。")
            """
        ),
        md("## 4. 保存 CSV 与 Excel"),
        code(
            """
            df_small = df_csv.head(5).copy()
            df_small.to_csv("../data/students_top5.csv", index=False, encoding="utf-8-sig")

            try:
                df_small.to_excel("../data/students_top5.xlsx", index=False)
                print("CSV 和 Excel 都已保存。")
            except Exception as e:
                print("CSV 已保存，Excel 保存失败：", e)
            """
        ),
        md("## 5. 读取脏数据"),
        code(
            """
            dirty = pd.read_csv("../data/students_dirty.csv")
            dirty
            """
        ),
        md("## 6. 检查缺失值"),
        code(
            """
            dirty.isna().sum()
            """
        ),
        md("## 7. 查看重复行"),
        code(
            """
            dirty[dirty.duplicated()]
            """
        ),
        md("## 8. 把本该是数字的列转成数字"),
        code(
            """
            num_cols = ["hours_studied", "attendance_rate", "python_score", "math_score", "passed"]

            cleaned = dirty.copy()
            for col in num_cols:
                cleaned[col] = pd.to_numeric(cleaned[col], errors="coerce")

            cleaned.dtypes
            """
        ),
        md("## 9. 删除重复值"),
        code(
            """
            cleaned = cleaned.drop_duplicates()
            cleaned
            """
        ),
        md("## 10. 标记明显异常值"),
        code(
            """
            cleaned.loc[cleaned["hours_studied"] < 0, "hours_studied"] = np.nan
            cleaned.loc[cleaned["python_score"] > 100, "python_score"] = np.nan
            cleaned.loc[(cleaned["attendance_rate"] < 0) | (cleaned["attendance_rate"] > 1), "attendance_rate"] = np.nan

            cleaned
            """
        ),
        md("## 11. 缺失值补全"),
        code(
            """
            cleaned["hours_studied"] = cleaned["hours_studied"].fillna(cleaned["hours_studied"].median())
            cleaned["attendance_rate"] = cleaned["attendance_rate"].fillna(cleaned["attendance_rate"].mean())
            cleaned["python_score"] = cleaned["python_score"].fillna(cleaned["python_score"].median())
            cleaned["math_score"] = cleaned["math_score"].fillna(cleaned["math_score"].median())
            cleaned["passed"] = cleaned["passed"].fillna(cleaned["passed"].mode()[0])

            cleaned
            """
        ),
        md("## 12. 再次检查"),
        code(
            """
            print("缺失值统计：")
            print(cleaned.isna().sum())
            print()
            print("描述统计：")
            display(cleaned.describe())
            """
        ),
        md(
            """
            ## 常见数据清洗动作总结

            在真实数据分析里，我们经常会按这个顺序工作：

            1. 先读入数据，确认列名和数据类型。
            2. 看缺失值有多少。
            3. 看有没有重复行。
            4. 把数值列强制转成数值。
            5. 识别不合理值，比如负数、超范围值。
            6. 决定是删除、修正还是补全。
            7. 清洗后重新做统计。
            """
        ),
        md("## 小练习\n\n尝试把 `city` 列中出现次数小于 2 的城市单独筛出来，看看哪些类别样本太少。"),
        code(
            """
            city_counts = cleaned["city"].value_counts()
            rare_cities = city_counts[city_counts < 2]
            rare_cities
            """
        ),
    ]


def nb05() -> list[dict]:
    return [
        md(
            """
            # 05 Matplotlib 入门：把数据画出来

            Matplotlib 是 Python 最基础、最常用的绘图库。本章采用更推荐的面向对象写法：

            ```python
            fig, ax = plt.subplots()
            ax.plot(...)
            ```

            这样在多图、多坐标轴时更清楚。
            """
        ),
        code(
            """
            import pandas as pd
            import matplotlib.pyplot as plt

            df = pd.read_csv("../data/students.csv")
            df["average_score"] = (df["python_score"] + df["math_score"]) / 2
            """
        ),
        md("## 1. 折线图"),
        code(
            """
            fig, ax = plt.subplots(figsize=(8, 4))
            ax.plot(df["hours_studied"], df["python_score"], marker="o")
            ax.set_title("Study Hours and Python Score")
            ax.set_xlabel("Hours Studied")
            ax.set_ylabel("Python Score")
            ax.grid(True, alpha=0.3)
            plt.show()
            """
        ),
        md("## 2. 散点图：观察两个变量关系"),
        code(
            """
            fig, ax = plt.subplots(figsize=(6, 4))
            ax.scatter(df["hours_studied"], df["python_score"], alpha=0.8)
            ax.set_title("Study Hours vs Python Score")
            ax.set_xlabel("Hours Studied")
            ax.set_ylabel("Python Score")
            ax.grid(True, alpha=0.3)
            plt.show()
            """
        ),
        md("## 3. 柱状图：比较类别"),
        code(
            """
            passed_counts = df["passed"].map({0: "Not Passed", 1: "Passed"}).value_counts()
            labels = passed_counts.index.tolist()
            counts = passed_counts.tolist()

            fig, ax = plt.subplots(figsize=(5, 4))
            ax.bar(labels, counts)
            ax.set_title("Pass Count")
            ax.set_ylabel("Students")
            plt.show()
            """
        ),
        md("## 4. 直方图：观察分布"),
        code(
            """
            fig, ax = plt.subplots(figsize=(6, 4))
            ax.hist(df["python_score"], bins=8, edgecolor="black", alpha=0.75)
            ax.set_title("Python Score Distribution")
            ax.set_xlabel("Python Score")
            ax.set_ylabel("Count")
            plt.show()
            """
        ),
        md("## 5. 多子图"),
        code(
            """
            fig, axes = plt.subplots(1, 2, figsize=(10, 4))

            axes[0].scatter(df["hours_studied"], df["python_score"])
            axes[0].set_title("Hours vs Python")
            axes[0].set_xlabel("Hours")
            axes[0].set_ylabel("Python Score")

            axes[1].hist(df["average_score"], bins=8, edgecolor="black")
            axes[1].set_title("Average Score")
            axes[1].set_xlabel("Average")

            fig.tight_layout()
            plt.show()
            """
        ),
        md("## 小练习\n\n画一张散点图：横轴为出勤率，纵轴为平均成绩。"),
        code(
            """
            fig, ax = plt.subplots(figsize=(6, 4))
            ax.scatter(df["attendance_rate"], df["average_score"])
            ax.set_title("Attendance Rate vs Average Score")
            ax.set_xlabel("Attendance Rate")
            ax.set_ylabel("Average Score")
            ax.grid(True, alpha=0.3)
            plt.show()
            """
        ),
    ]


def nb06() -> list[dict]:
    return [
        md(
            """
            # 06 scikit-learn 入门：训练第一个机器学习模型

            scikit-learn 是经典机器学习最常用的 Python 库。本章用学生学习数据做一个二分类模型：

            - 输入：学习小时数、出勤率、Python 成绩、数学成绩。
            - 输出：是否通过。

            注意：这个数据集很小，模型只是教学示例，不代表真实业务效果。
            """
        ),
        code(
            """
            import pandas as pd

            from sklearn.model_selection import train_test_split
            from sklearn.pipeline import Pipeline
            from sklearn.preprocessing import StandardScaler
            from sklearn.linear_model import LogisticRegression
            from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

            df = pd.read_csv("../data/students.csv")
            df.head()
            """
        ),
        md("## 1. 准备特征 X 和标签 y"),
        code(
            """
            features = ["hours_studied", "attendance_rate", "python_score", "math_score"]
            X = df[features]
            y = df["passed"]

            print(X.head())
            print(y.head())
            """
        ),
        md("## 2. 划分训练集和测试集"),
        code(
            """
            X_train, X_test, y_train, y_test = train_test_split(
                X,
                y,
                test_size=0.25,
                random_state=42,
                stratify=y,
            )

            print("训练集:", X_train.shape)
            print("测试集:", X_test.shape)
            """
        ),
        md("## 3. 用 Pipeline 组织流程"),
        code(
            """
            model = Pipeline([
                ("scaler", StandardScaler()),
                ("classifier", LogisticRegression(random_state=42)),
            ])

            model.fit(X_train, y_train)
            """
        ),
        md("## 4. 预测和评估"),
        code(
            """
            y_pred = model.predict(X_test)

            print("准确率:", accuracy_score(y_test, y_pred))
            print("混淆矩阵:")
            print(confusion_matrix(y_test, y_pred))
            print()
            print(classification_report(y_test, y_pred))
            """
        ),
        md("## 5. 用模型预测新同学"),
        code(
            """
            new_students = pd.DataFrame([
                {"hours_studied": 9, "attendance_rate": 0.90, "python_score": 82, "math_score": 85},
                {"hours_studied": 2, "attendance_rate": 0.55, "python_score": 45, "math_score": 50},
            ])

            predictions = model.predict(new_students)
            probabilities = model.predict_proba(new_students)

            new_students["predicted_passed"] = predictions
            new_students["pass_probability"] = probabilities[:, 1]
            new_students
            """
        ),
        md(
            """
            ## 机器学习入门的几个重要习惯

            - 训练模型前先明确：`X` 是输入，`y` 是目标。
            - 不要用测试集训练模型。
            - 预处理步骤要放进 `Pipeline`，这样更不容易出错。
            - 评估不能只看一次结果，真实项目需要更多数据和交叉验证。
            """
        ),
        md("## 小练习\n\n尝试删掉 `math_score` 特征，再训练一次模型，观察准确率是否变化。"),
        code(
            """
            features2 = ["hours_studied", "attendance_rate", "python_score"]
            X2 = df[features2]
            y2 = df["passed"]

            X_train2, X_test2, y_train2, y_test2 = train_test_split(
                X2, y2, test_size=0.25, random_state=42, stratify=y2
            )

            model2 = Pipeline([
                ("scaler", StandardScaler()),
                ("classifier", LogisticRegression(random_state=42)),
            ])
            model2.fit(X_train2, y_train2)
            y_pred2 = model2.predict(X_test2)
            print("准确率:", accuracy_score(y_test2, y_pred2))
            """
        ),
    ]


def nb07() -> list[dict]:
    return [
        md(
            """
            # 07 综合项目：学生学习数据分析与通过预测

            本章把前面学过的内容串起来，完成一个小型数据分析项目：

            1. 读取数据。
            2. 理解字段。
            3. 做统计分析。
            4. 画图观察规律。
            5. 训练一个简单模型。
            6. 写出结论。
            """
        ),
        code(
            """
            import pandas as pd
            import matplotlib.pyplot as plt

            from sklearn.model_selection import train_test_split
            from sklearn.pipeline import Pipeline
            from sklearn.preprocessing import StandardScaler
            from sklearn.ensemble import RandomForestClassifier
            from sklearn.metrics import classification_report

            df = pd.read_csv("../data/students.csv")
            df["average_score"] = (df["python_score"] + df["math_score"]) / 2
            df.head()
            """
        ),
        md("## 1. 数据概览"),
        code(
            """
            print("数据形状:", df.shape)
            display(df.head())
            display(df.describe())
            """
        ),
        md("## 2. 通过率"),
        code(
            """
            pass_rate = df["passed"].mean()
            print(f"通过率: {pass_rate:.1%}")
            """
        ),
        md("## 3. 学习时间和成绩的关系"),
        code(
            """
            fig, ax = plt.subplots(figsize=(6, 4))
            colors = df["passed"].map({0: "tomato", 1: "steelblue"})
            ax.scatter(df["hours_studied"], df["average_score"], c=colors, alpha=0.85)
            ax.set_title("Study Hours vs Average Score")
            ax.set_xlabel("Hours Studied")
            ax.set_ylabel("Average Score")
            ax.grid(True, alpha=0.3)
            plt.show()
            """
        ),
        md("## 4. 分组比较"),
        code(
            """
            summary = df.groupby("passed")[["hours_studied", "attendance_rate", "average_score"]].mean()
            summary
            """
        ),
        md("## 5. 训练模型"),
        code(
            """
            features = ["hours_studied", "attendance_rate", "python_score", "math_score"]
            X = df[features]
            y = df["passed"]

            X_train, X_test, y_train, y_test = train_test_split(
                X, y, test_size=0.25, random_state=42, stratify=y
            )

            model = Pipeline([
                ("scaler", StandardScaler()),
                ("classifier", RandomForestClassifier(n_estimators=100, random_state=42)),
            ])

            model.fit(X_train, y_train)
            y_pred = model.predict(X_test)
            print(classification_report(y_test, y_pred))
            """
        ),
        md("## 6. 特征重要性"),
        code(
            """
            classifier = model.named_steps["classifier"]
            importance = pd.Series(classifier.feature_importances_, index=features).sort_values()
            feature_names = importance.index.tolist()
            feature_scores = importance.tolist()

            fig, ax = plt.subplots(figsize=(6, 4))
            ax.barh(feature_names, feature_scores)
            ax.set_title("Feature Importance")
            ax.set_xlabel("Importance")
            plt.show()
            """
        ),
        md(
            """
            ## 项目结论模板

            可以尝试用下面的方式写结论：

            - 本数据集中，通过同学的平均学习时间和出勤率更高。
            - Python 成绩、数学成绩和通过结果有明显关系。
            - 当前数据量很小，模型结果只能作为演示，不能直接用于真实决策。
            - 如果要做真实项目，需要更多样本、更多特征，并做更严谨的评估。
            """
        ),
        md("## 结课练习\n\n把本项目换成你自己的数据表，重复完成读取、统计、画图、建模四步。"),
    ]


def write_course_files() -> None:
    COURSE_DIR.mkdir(exist_ok=True)
    NOTEBOOK_DIR.mkdir(parents=True, exist_ok=True)
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    write_student_data()
    write_dirty_student_data()
    write_excel_and_mat_samples()
    write_text(
        COURSE_DIR / "requirements.txt",
        "\n".join([
            "numpy",
            "pandas",
            "matplotlib",
            "scikit-learn",
            "scipy",
            "openpyxl",
            "jupyter",
        ]),
    )
    write_text(
        COURSE_DIR / "README.md",
        "\n".join([
            "# Python 数据分析入门课",
            "",
            "这是一门面向零基础同学的 Python 数据分析入门课程，使用 Jupyter Notebook 编写。课程内容包括 Python 简单语法、`print`、列表和字典、NumPy、Pandas、Matplotlib、scikit-learn，以及一个综合小项目。",
            "",
            "## 目录",
            "",
            "- `notebooks/00_course_overview.ipynb`：课程导览与环境检查",
            "- `notebooks/01_python_basics.ipynb`：Python 基础、print、变量、数字、字符串",
            "- `notebooks/02_data_structures_flow.ipynb`：列表、字典、条件、循环、函数",
            "- `notebooks/03_numpy_intro.ipynb`：NumPy 数组和向量化计算",
            "- `notebooks/04_pandas_intro.ipynb`：Pandas 表格数据分析",
            "- `notebooks/04_5_file_io_and_cleaning.ipynb`：文件读写、数据清洗与缺失值补全",
            "- `notebooks/05_matplotlib_intro.ipynb`：Matplotlib 数据可视化",
            "- `notebooks/06_sklearn_intro.ipynb`：scikit-learn 机器学习入门",
            "- `notebooks/07_mini_project.ipynb`：综合项目",
            "",
            "## 使用方法",
            "",
            "在本目录下安装依赖：",
            "",
            "```bash",
            "pip install -r requirements.txt",
            "```",
            "",
            "启动 Jupyter：",
            "",
            "```bash",
            "jupyter notebook",
            "```",
            "",
            "然后按顺序打开 `notebooks` 文件夹里的课程。",
            "",
            "## 数据",
            "",
            "示例数据位于 `data/students.csv`、`data/students_dirty.csv`，并尽量自动生成 `data/students.xlsx` 与 `data/students_scores.mat`。所有 notebook 都使用相对路径读取数据，因此建议从 `notebooks` 目录中直接打开课程文件运行。",
        ]),
    )

    notebooks = {
        "00_course_overview.ipynb": nb00(),
        "01_python_basics.ipynb": nb01(),
        "02_data_structures_flow.ipynb": nb02(),
        "03_numpy_intro.ipynb": nb03(),
        "04_pandas_intro.ipynb": nb04(),
        "04_5_file_io_and_cleaning.ipynb": nb045(),
        "05_matplotlib_intro.ipynb": nb05(),
        "06_sklearn_intro.ipynb": nb06(),
        "07_mini_project.ipynb": nb07(),
    }
    for name, cells in notebooks.items():
        write_notebook(name, cells)


if __name__ == "__main__":
    write_course_files()
    print(f"Wrote course to {COURSE_DIR}")
