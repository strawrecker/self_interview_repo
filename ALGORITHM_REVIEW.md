# 互联网大厂算法面试复习总表

面向 Python + C++ / STL 的一站式复习资料：题型、模板、识别信号、例题与高频数据结构。

生成日期：2026-03-14

## 使用方式

- 先从 P0 主题开始：数组、排序、二分、哈希、栈队列、树、图、DP。
- 每个主题先看“识别信号”，再抄一遍模板，最后刷 2 到 4 道例题。
- Python 重点熟悉 list / dict / set / deque / heapq / bisect；C++ 重点熟悉 vector / string / unordered_map / map / set / priority_queue。
- 如果时间紧，只保留 P0 + P1；如果时间够，再补 P2 的红黑树、线段树、数位 DP、KMP/哈希等进阶内容。

## 复习节奏

- **第 1 轮：找回手感**：排序、二分、双指针、滑动窗口、哈希、栈队列、链表。目标：把 P0 模板写到不看资料也能默写。
- **第 2 轮：补核心中级题**：树、图遍历、拓扑排序、并查集、最短路、基础 DP。目标：看到题能先判断属于哪种模式。
- **第 3 轮：冲击中高频难点**：背包、LIS、树形 DP、Trie、堆、设计题、字符串算法。目标：能解释复杂度、边界和为什么这样设计。
- **第 4 轮：模拟面试**：口述思路、手写代码、跑样例、分析复杂度、补测试用例。目标：把“会做”升级成“能在白板/在线编译器里稳定写对”。

## 常见复杂度速查

| 结构 / 算法 | 查询 | 修改 | 备注 |
| --- | --- | --- | --- |
| 数组 / vector 随机访问 | O(1) | O(1) | 插入中间是 O(n) |
| 链表已知节点插删 | O(1) | O(1) | 但查找仍是 O(n) |
| 哈希表 dict / unordered_map | 均摊 O(1) | 均摊 O(1) | 最坏会退化 |
| 平衡树 map / set | O(log n) | O(log n) | 有序、支持前驱后继 |
| 堆 heapq / priority_queue | top O(1) | push/pop O(log n) | 适合 Top K |
| 队列 / deque 两端 | O(1) | O(1) | 滑动窗口常用 |
| 并查集 | 近似 O(1) | 近似 O(1) | 路径压缩 + 按秩合并 |
| 线段树 | O(log n) | O(log n) | 区间查询 / 区间修改 |
| 二分查找 | O(log n) | - | 前提通常是单调性 |
| 图 DFS / BFS | O(V + E) | - | 邻接表比邻接矩阵更常用 |

## Python 常用库

| 工具 | 用途 | 面试提醒 |
| --- | --- | --- |
| `list` | 动态数组 / 栈 | append、pop、索引访问；头部插入删除慢 |
| `dict` | 哈希表 | 默认最常用；频次统计、去重、映射 |
| `set` | 哈希集合 | 判重、集合运算 |
| `collections.deque` | 双端队列 | BFS、单调队列、0-1 BFS |
| `heapq` | 最小堆 | Top K、流式中位数；最大堆通常存负数 |
| `bisect` | 二分工具 | bisect_left / bisect_right |
| `collections.Counter` | 计数器 | 字符频次、Top K 频率 |
| `itertools.accumulate` | 前缀和 | 也可以自己手写前缀和数组 |
| `functools.lru_cache` | 记忆化搜索 | DFS + DP 很实用 |

## C++ / STL 常用库

| 工具 | 用途 | 面试提醒 |
| --- | --- | --- |
| `vector` | 动态数组 | 面试必会；随机访问 O(1) |
| `string` | 字符串 | substr / find / compare 常见 |
| `deque` | 双端队列 | 头尾都快；窗口问题常用 |
| `queue / stack` | 队列 / 栈 | BFS、括号、递归改迭代 |
| `priority_queue` | 堆 | 默认大根堆；小根堆写 greater<int> |
| `unordered_map / unordered_set` | 哈希 | 均摊 O(1)，大多数题首选 |
| `map / set / multiset` | 有序平衡树 | 通常是红黑树实现，支持 O(log n) 有序操作 |
| `sort / lower_bound / upper_bound` | 算法库 | 排序、二分、去重、区间边界 |
| `nth_element` | 快速选择 | 第 k 小 / 第 k 大 很好用 |
| `accumulate / gcd / lcm` | 数值工具 | 前缀、统计、数学题 |

## OJ 在线编程输入输出速查

- 先写 `import sys` 和 `input = sys.stdin.readline`，大多数 OJ 都够用。
- 读到文件末尾时，用 `for line in sys.stdin:`。
- 题目给了 `t` 组数据，就先读 `t = int(input())`，然后循环 `t` 次。
- 字符串里可能有空格，这时不要 `split()`，而要 `input().rstrip("\n")`。
- 输出数组时最常见写法是 `print(*ans)`。
- 倒置字符串直接用 `s[::-1]`。
- 格式化小数常用 `f"{x:.3f}"`，补前导零常用 `f"{n:09d}"`。
- SPJ 题通常更看结果是否满足条件，不一定要求唯一答案。

### 1. 只有输出

- 模式：固定输出
- 说明：不读输入，直接输出指定字符串。
- 提醒：题面可能把字符一行一行拆开展示，但本质仍然是输出完整结果。

```python
print("Hello Nowcoder!")
```

### 2. 单组 A+B

- 模式：单组整数输入
- 说明：最基础的两个整数读入与输出。
- 提醒：记住 `map(int, input().split())` 这一行。

```python
import sys
input = sys.stdin.readline

a, b = map(int, input().split())
print(a + b)
```

### 3. 多组 A+B，EOF 形式

- 模式：读到文件末尾
- 说明：OJ 输入最常见模板之一。
- 提醒：你刚才写的就是这个模板，完全正确。

```python
import sys

for line in sys.stdin:
    a, b = map(int, line.split())
    print(a + b)
```

### 4. 多组 A+B，T 组形式

- 模式：先给组数
- 说明：先读一行 `t`，然后循环处理每组输入。
- 提醒：大多数笔试题都是这种模式。

```python
import sys
input = sys.stdin.readline

t = int(input())
for _ in range(t):
    a, b = map(int, input().split())
    print(a + b)
```

### 5. 多组 A+B，0 0 结束

- 模式：哨兵结束
- 说明：不是 EOF，而是用特殊输入表示结束。
- 提醒：记得先判断结束条件，再输出。

```python
import sys
input = sys.stdin.readline

while True:
    a, b = map(int, input().split())
    if a == 0 and b == 0:
        break
    print(a + b)
```

### 6. 单组一维数组求和

- 模式：长度 + 一维数组
- 说明：先读 `n`，再读第二行数组。
- 提醒：大多数 OJ 会保证第二行元素个数就是 `n`。

```python
import sys
input = sys.stdin.readline

n = int(input())
arr = list(map(int, input().split()))
print(sum(arr))
```

### 7. 多组一维数组，T 组形式

- 模式：T 组 + 数组
- 说明：每组先给数组长度，再给数组内容。
- 提醒：注意总数据量约束通常会写成 `sum n <= ...`。

```python
import sys
input = sys.stdin.readline

t = int(input())
for _ in range(t):
    n = int(input())
    arr = list(map(int, input().split()))
    print(sum(arr))
```

### 8. 单组二维数组求和

- 模式：n 行 m 列
- 说明：二维数组题不一定真的要存下来，边读边累加更省空间。
- 提醒：如果只求和、最值、计数，通常没必要完整存矩阵。

```python
import sys
input = sys.stdin.readline

n, m = map(int, input().split())
ans = 0
for _ in range(n):
    ans += sum(map(int, input().split()))
print(ans)
```

### 9. 多组二维数组，T 组形式

- 模式：T 组 + 二维数组
- 说明：二维矩阵版本的多测输入。
- 提醒：这类题重点不是算法，而是别把循环层数写乱。

```python
import sys
input = sys.stdin.readline

t = int(input())
for _ in range(t):
    n, m = map(int, input().split())
    ans = 0
    for _ in range(n):
        ans += sum(map(int, input().split()))
    print(ans)
```

### 10. 单组字符串倒置

- 模式：长度 + 字符串
- 说明：最常见字符串输入输出模板。
- 提醒：很多题给了 `n`，但 Python 里其实不一定非要用它。

```python
import sys
input = sys.stdin.readline

n = int(input())
s = input().strip()
print(s[::-1])
```

### 11. 多组字符串倒置，T 组形式

- 模式：T 组 + 字符串
- 说明：和第 10 题完全同模版，只是外面多一层循环。
- 提醒：这类题面试时重点是别犯低级输入错误。

```python
import sys
input = sys.stdin.readline

t = int(input())
for _ in range(t):
    n = int(input())
    s = input().strip()
    print(s[::-1])
```

### 12. 单组二维字符数组，行列都倒置

- 模式：字符矩阵
- 说明：行倒序 + 每行字符倒序。
- 提醒：如果题目只要求输出结果，不一定要转成二维列表。

```python
import sys
input = sys.stdin.readline

n, m = map(int, input().split())
rows = [input().strip() for _ in range(n)]
for row in rows[::-1]:
    print(row[::-1])
```

### 13. 多组带空格字符串，去空格后倒置

- 模式：字符串包含空格
- 说明：这一类题最容易因为错误使用 `split()` 而丢空格。
- 提醒：一定要用 `rstrip("\n")` 保留正文中的空格。

```python
import sys
input = sys.stdin.readline

t = int(input())
for _ in range(t):
    n = int(input())
    s = input().rstrip("\n")
    print(s.replace(" ", "")[::-1])
```

### 14. 保留 3 位小数

- 模式：格式化输出
- 说明：小数保留位数是 OJ 的经典格式题。
- 提醒：Python 最稳的写法就是 f-string。

```python
import sys
input = sys.stdin.readline

x = float(input())
print(f"{x:.3f}")
```

### 15. 补前导零到 9 位

- 模式：整数格式化
- 说明：字符串格式化题，常见于签到或基础 IO 练习。
- 提醒：记住 `:09d` 表示不够 9 位前面补 0。

```python
import sys
input = sys.stdin.readline

n = int(input())
print(f"{n:09d}")
```

### 16. YES / NO 判断

- 模式：SPJ 大小写宽松
- 说明：奇偶判断 + 特殊判题。
- 提醒：SPJ 常允许 `Yes`、`YES`、`yes` 等不同大小写。

```python
import sys
input = sys.stdin.readline

n = int(input())
print("YES" if n % 2 else "NO")
```

### 17. 浮点误差判定

- 模式：SPJ 浮点数
- 说明：结果误差在允许范围内即可通过，不要求和样例完全一致。
- 提醒：这类题通常不需要刻意卡格式，直接输出数值即可。

```python
import sys
import math
input = sys.stdin.readline

r = int(input())
print(math.pi * r * r)
```

### 18. 构造数组，元素和为 m

- 模式：SPJ 构造题
- 说明：答案不唯一，只要满足条件就能过。
- 提醒：最简单构造是前 `n-1` 个都放 1，最后一个补足总和。

```python
import sys
input = sys.stdin.readline

n, m = map(int, input().split())
ans = [1] * (n - 1) + [m - (n - 1)]
print(*ans)
```

## 题型导航

- [P0] **排序、分治与快速选择**：所有题目的基础。你要会复杂度、稳定性、原地与非原地排序，以及 partition 思想。 关键词：排序 / 快排 / 归并 / partition / quickselect / 稳定性
- [P0] **二分查找与答案二分**：看到“有序”“最小满足条件”“最大可行值”就要想到二分。 关键词：二分 / lower_bound / upper_bound / 单调性 / 答案二分
- [P0] **双指针与滑动窗口**：字符串和数组的超高频模式。一个题看到“连续区间”“最长最短”“去重”就该先想窗口。 关键词：双指针 / 滑动窗口 / 左右指针 / 子串 / 子数组
- [P0] **前缀和、差分与扫描线**：凡是“多次区间求和”“统计满足某条件的子数组”“很多区间加减”都先想前缀和 / 差分。 关键词：前缀和 / 差分 / 扫描线 / 区间和 / 哈希前缀
- [P0] **哈希表与频次统计**：几乎是面试最常用的数据结构。查找、频次统计、映射、去重、分组都靠它。 关键词：哈希 / dict / unordered_map / 计数 / 分组
- [P0] **栈、队列、单调栈与单调队列**：一类非常高频的“结构化思维”题。会用它的人几分钟写完，不会的人容易卡死。 关键词：栈 / 队列 / 单调栈 / 单调队列 / next greater
- [P0] **堆、Top K 与双堆**：只要题目提到实时维护最大值 / 最小值 / 第 k 大，优先想堆。 关键词：堆 / priority_queue / heapq / Top K / 双堆
- [P0] **链表基础与经典操作**：链表题本身不难，但非常考代码细节、指针顺序和 dummy node 的使用习惯。 关键词：链表 / 快慢指针 / dummy node / 翻转 / 合并
- [P0] **二叉树遍历、递归与层序遍历**：二叉树题极高频。你要做到看到题就能快速判断是 DFS、BFS 还是树形 DP。 关键词：树 / DFS / BFS / 递归 / 层序遍历 / 前中后序
- [P1] **BST、平衡树与红黑树**：BST 与平衡树是“有序数据结构”的核心。红黑树在面试中更常被问概念，而不是完整手写实现。 关键词：BST / AVL / 红黑树 / set / map / 有序容器
- [P1] **Trie、字典树与 XOR Trie**：字符串前缀检索和位运算异或最大值的常见武器。 关键词：Trie / 字典树 / 前缀树 / XOR / 字符串索引
- [P0] **回溯、DFS 与分治搜索**：回溯题的本质是“枚举一棵决策树”，关键在于状态设计、撤销操作和剪枝。 关键词：回溯 / DFS / 子集 / 排列 / 组合 / 剪枝
- [P1] **贪心与区间问题**：很多题不是 DP，而是“证明局部最优能导向全局最优”。 关键词：贪心 / 区间 / 排序 / 局部最优 / 覆盖
- [P0] **图遍历：DFS、BFS 与网格图**：图题第一步永远是建模：点是什么、边是什么、有向还是无向、权重有没有。 关键词：图 / DFS / BFS / 邻接表 / 网格图 / 连通块
- [P1] **拓扑排序与 DAG**：依赖关系题几乎都能抽象成 DAG。无环时才能有拓扑序。 关键词：拓扑排序 / DAG / 入度 / 课程表 / 有向图
- [P1] **并查集、连通块与最小生成树**：并查集非常适合处理动态连通性；Kruskal 算法几乎离不开它。 关键词：并查集 / DSU / Union Find / MST / Kruskal
- [P1] **最短路：Dijkstra、0-1 BFS、Bellman-Ford、Floyd**：图上最短路是经典高频追问点，尤其是 Dijkstra 和无权 BFS 的区别必须清楚。 关键词：最短路 / Dijkstra / Bellman-Ford / Floyd / 0-1 BFS
- [P2] **树上算法：LCA、直径、二叉提升与树形 DP**：如果面试官开始追问树的更深层技巧，这一块就是加分区。 关键词：LCA / 树直径 / binary lifting / 树形DP / reroot
- [P0] **动态规划入门：线性 DP 与网格 DP**：DP 是面试必考大项。最重要的是能把问题拆成状态、转移和初始化。 关键词：DP / 动态规划 / 线性DP / 网格DP / 状态转移
- [P1] **背包、LIS、字符串 DP、区间 DP 与数位 DP**：这部分是中高级 DP 的核心集合，常常决定你能不能过 harder 的面试题。 关键词：背包 / LIS / LCS / 区间DP / digit DP / 状态压缩
- [P2] **Fenwick 树、线段树与懒标记**：面试里不一定必问，但一旦问到就是非常强的区分项。 关键词：树状数组 / Fenwick / 线段树 / Segment Tree / Lazy Propagation
- [P2] **字符串算法：KMP、Z、滚动哈希与 Manacher**：不是每轮都考，但如果你会，很多字符串 hard 题会立刻降维。 关键词：KMP / Z algorithm / rolling hash / Manacher / 字符串匹配
- [P1] **位运算、组合枚举与数学基础**：位运算和基础数论是高性价比知识点，很多题会突然因为它而大幅简化。 关键词：bitmask / 位运算 / 快速幂 / gcd / 质数 / 组合数
- [P1] **设计题数据结构：LRU、LFU、Min Stack、RandomizedSet**：大厂非常爱问“设计一个支持若干操作且复杂度满足要求的数据结构”。 关键词：设计题 / LRU / LFU / RandomizedSet / O(1)

## [P0] 排序、分治与快速选择

所有题目的基础。你要会复杂度、稳定性、原地与非原地排序，以及 partition 思想。

### 识别信号

- 题目直接要求排序、找第 k 大 / 第 k 小、统计逆序对。
- 需要先排序再双指针、贪心或合并区间。
- 面试官让你手写快排 / 归并排序。

### 核心要点

- 快速排序平均 O(n log n)，最坏 O(n^2)，不稳定，但原地。
- 归并排序稳定、时间 O(n log n)，额外空间 O(n)。
- 快速选择利用 partition，把找第 k 大做到平均 O(n)。
- 知道 C++ 里 `sort` 很快，但基础排序仍要会手写。

### 常见坑

- 快排 pivot 选取不当会退化；重复元素多时要注意边界。
- 归并时别忘了把剩余部分拼接上去。
- 找第 k 大时注意和第 k 小之间的下标换算。

### Python 模板

```python
def quick_sort(nums, l, r):
    if l >= r:
        return
    pivot = nums[(l + r) // 2]
    i, j = l, r
    while i <= j:
        while nums[i] < pivot:
            i += 1
        while nums[j] > pivot:
            j -= 1
        if i <= j:
            nums[i], nums[j] = nums[j], nums[i]
            i += 1
            j -= 1
    quick_sort(nums, l, j)
    quick_sort(nums, i, r)

def merge_sort(nums):
    if len(nums) <= 1:
        return nums
    mid = len(nums) // 2
    left = merge_sort(nums[:mid])
    right = merge_sort(nums[mid:])
    ans = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            ans.append(left[i])
            i += 1
        else:
            ans.append(right[j])
            j += 1
    ans.extend(left[i:])
    ans.extend(right[j:])
    return ans

def quick_select(nums, k):  # 第 k 大
    k = len(nums) - k

    def select(l, r):
        pivot = nums[(l + r) // 2]
        i, j = l, r
        while i <= j:
            while nums[i] < pivot:
                i += 1
            while nums[j] > pivot:
                j -= 1
            if i <= j:
                nums[i], nums[j] = nums[j], nums[i]
                i += 1
                j -= 1
        if k <= j:
            return select(l, j)
        if k >= i:
            return select(i, r)
        return nums[k]

    return select(0, len(nums) - 1)
```

### C++ 模板

```cpp
#include <bits/stdc++.h>
using namespace std;

void quickSort(vector<int>& a, int l, int r) {
    if (l >= r) return;
    int pivot = a[(l + r) >> 1];
    int i = l, j = r;
    while (i <= j) {
        while (a[i] < pivot) ++i;
        while (a[j] > pivot) --j;
        if (i <= j) swap(a[i++], a[j--]);
    }
    quickSort(a, l, j);
    quickSort(a, i, r);
}

vector<int> mergeSort(const vector<int>& a) {
    if (a.size() <= 1) return a;
    int mid = (int)a.size() / 2;
    vector<int> left(a.begin(), a.begin() + mid);
    vector<int> right(a.begin() + mid, a.end());
    left = mergeSort(left);
    right = mergeSort(right);
    vector<int> ans;
    int i = 0, j = 0;
    while (i < (int)left.size() && j < (int)right.size()) {
        if (left[i] <= right[j]) ans.push_back(left[i++]);
        else ans.push_back(right[j++]);
    }
    while (i < (int)left.size()) ans.push_back(left[i++]);
    while (j < (int)right.size()) ans.push_back(right[j++]);
    return ans;
}

int kthLargest(vector<int> nums, int k) {
    nth_element(nums.begin(), nums.end() - k, nums.end());
    return nums[nums.size() - k];
}
```

### 例题

- `912` Sort an Array [M]：快排 / 归并 / 堆排模板
- `215` Kth Largest Element in an Array [M]：快速选择 / 堆
- `56` Merge Intervals [M]：排序后线性扫描
- `493` Reverse Pairs [H]：归并排序统计答案

## [P0] 二分查找与答案二分

看到“有序”“最小满足条件”“最大可行值”就要想到二分。

### 识别信号

- 数组有序，或某个判定函数随着答案变化单调。
- 要求最左、最右位置，或者最小可行值 / 最大不可行值。
- 题目规模很大，暴力枚举答案会超时。

### 核心要点

- 先想清楚区间定义：闭区间 [l, r] 还是左闭右开 [l, r)。
- 模板最核心的是：`while l < r` 与判定函数。
- 答案二分常配合贪心、前缀和、Dijkstra、滑动窗口判定。

### 常见坑

- mid 更新时注意避免死循环。
- 左边界和右边界模板别混。
- 答案二分必须先证明单调性。

### Python 模板

```python
from bisect import bisect_left

def lower_bound(nums, target):
    l, r = 0, len(nums)
    while l < r:
        mid = (l + r) // 2
        if nums[mid] >= target:
            r = mid
        else:
            l = mid + 1
    return l

def answer_binary_search(lo, hi, check):
    while lo < hi:
        mid = (lo + hi) // 2
        if check(mid):
            hi = mid
        else:
            lo = mid + 1
    return lo
```

### C++ 模板

```cpp
int lowerBound(const vector<int>& nums, int target) {
    int l = 0, r = nums.size();
    while (l < r) {
        int mid = l + (r - l) / 2;
        if (nums[mid] >= target) r = mid;
        else l = mid + 1;
    }
    return l;
}

int answerBinarySearch(int lo, int hi, function<bool(int)> check) {
    while (lo < hi) {
        int mid = lo + (hi - lo) / 2;
        if (check(mid)) hi = mid;
        else lo = mid + 1;
    }
    return lo;
}
```

### 例题

- `704` Binary Search [E]：标准模板
- `35` Search Insert Position [E]：lower_bound
- `33` Search in Rotated Sorted Array [M]：二分 + 分类讨论
- `875` Koko Eating Bananas [M]：答案二分
- `153` Find Minimum in Rotated Sorted Array [M]：边界判断

## [P0] 双指针与滑动窗口

字符串和数组的超高频模式。一个题看到“连续区间”“最长最短”“去重”就该先想窗口。

### 识别信号

- 题目涉及连续子数组、连续子串、最长 / 最短区间。
- 数组有序后，用左右指针夹逼答案。
- 窗口内只关心频次、和、种类数、是否满足约束。

### 核心要点

- 双指针常用于有序数组、链表、回文和区间夹逼。
- 滑动窗口本质是“右扩 + 左缩”，让区间始终保持合法。
- 最常见的状态是频次表、distinct 数、窗口和。

### 常见坑

- 窗口收缩条件写错最容易出 bug。
- 需要分清“恰好满足”“至少满足”“至多满足”。
- 很多窗口题需要先写出不变量，再决定什么时候更新答案。

### Python 模板

```python
def length_of_longest_substring(s: str) -> int:
    seen = {}
    left = 0
    ans = 0
    for right, ch in enumerate(s):
        if ch in seen and seen[ch] >= left:
            left = seen[ch] + 1
        seen[ch] = right
        ans = max(ans, right - left + 1)
    return ans

def two_sum_sorted(nums, target):
    l, r = 0, len(nums) - 1
    while l < r:
        s = nums[l] + nums[r]
        if s == target:
            return [l, r]
        if s < target:
            l += 1
        else:
            r -= 1
    return []
```

### C++ 模板

```cpp
int lengthOfLongestSubstring(string s) {
    unordered_map<char, int> pos;
    int left = 0, ans = 0;
    for (int right = 0; right < (int)s.size(); ++right) {
        if (pos.count(s[right]) && pos[s[right]] >= left) {
            left = pos[s[right]] + 1;
        }
        pos[s[right]] = right;
        ans = max(ans, right - left + 1);
    }
    return ans;
}

vector<int> twoSumSorted(const vector<int>& nums, int target) {
    int l = 0, r = nums.size() - 1;
    while (l < r) {
        int sum = nums[l] + nums[r];
        if (sum == target) return {l, r};
        if (sum < target) ++l;
        else --r;
    }
    return {};
}
```

### 例题

- `167` Two Sum II - Input Array Is Sorted [M]：双指针夹逼
- `11` Container With Most Water [M]：贪心式双指针
- `42` Trapping Rain Water [H]：双指针 / 单调栈
- `3` Longest Substring Without Repeating Characters [M]：滑动窗口
- `76` Minimum Window Substring [H]：窗口收缩逻辑

## [P0] 前缀和、差分与扫描线

凡是“多次区间求和”“统计满足某条件的子数组”“很多区间加减”都先想前缀和 / 差分。

### 识别信号

- 重复询问某个子数组 / 子矩阵的和。
- 统计和为 k 的子数组个数、最长长度。
- 很多区间加一减一，最终只关心每个点的累积值。

### 核心要点

- 前缀和把区间和化成两次查询之差。
- 哈希 + 前缀和可统计某些和出现了多少次。
- 差分数组适合离线区间修改，最后一遍前缀恢复。

### 常见坑

- 前缀和数组通常多开一位，避免边界特判。
- 哈希统计时先查再加还是先加再查，顺序别写反。
- 二维前缀和和差分的下标偏移很容易出错。

### Python 模板

```python
def subarray_sum(nums, k):
    cnt = {0: 1}
    prefix = 0
    ans = 0
    for x in nums:
        prefix += x
        ans += cnt.get(prefix - k, 0)
        cnt[prefix] = cnt.get(prefix, 0) + 1
    return ans

def apply_diff(n, updates):
    diff = [0] * (n + 1)
    for l, r, val in updates:
        diff[l] += val
        if r + 1 < len(diff):
            diff[r + 1] -= val
    ans = [0] * n
    cur = 0
    for i in range(n):
        cur += diff[i]
        ans[i] = cur
    return ans
```

### C++ 模板

```cpp
int subarraySum(vector<int>& nums, int k) {
    unordered_map<int, int> cnt;
    cnt[0] = 1;
    int prefix = 0, ans = 0;
    for (int x : nums) {
        prefix += x;
        if (cnt.count(prefix - k)) ans += cnt[prefix - k];
        ++cnt[prefix];
    }
    return ans;
}

vector<int> applyDiff(int n, const vector<array<int, 3>>& updates) {
    vector<int> diff(n + 1, 0), ans(n);
    for (auto [l, r, val] : updates) {
        diff[l] += val;
        if (r + 1 < (int)diff.size()) diff[r + 1] -= val;
    }
    int cur = 0;
    for (int i = 0; i < n; ++i) {
        cur += diff[i];
        ans[i] = cur;
    }
    return ans;
}
```

### 例题

- `560` Subarray Sum Equals K [M]：哈希 + 前缀和
- `523` Continuous Subarray Sum [M]：模运算 + 前缀和
- `1094` Car Pooling [M]：差分数组
- `304` Range Sum Query 2D - Immutable [M]：二维前缀和

## [P0] 哈希表与频次统计

几乎是面试最常用的数据结构。查找、频次统计、映射、去重、分组都靠它。

### 识别信号

- 题目出现“是否出现过”“频次”“分组”“映射”“O(1) 查询”。
- 需要把值映射到下标、频次、列表。
- 想要把暴力 O(n^2) 降到 O(n)。

### 核心要点

- 判断元素是否存在，用 set；统计次数，用 dict / Counter。
- 哈希表是无序的；需要有序就换 map / set。
- 字符串分组常用排序后的字符串或频次数组做 key。

### 常见坑

- Python 里可变对象不能直接作为 key。
- C++ 自定义哈希要注意 pair / tuple 场景。
- unordered_map 最坏复杂度会退化，但面试中通常可接受。

### Python 模板

```python
from collections import defaultdict

def group_anagrams(strs):
    groups = defaultdict(list)
    for s in strs:
        key = tuple(sorted(s))
        groups[key].append(s)
    return list(groups.values())

def longest_consecutive(nums):
    s = set(nums)
    ans = 0
    for x in s:
        if x - 1 not in s:
            cur = x
            length = 1
            while cur + 1 in s:
                cur += 1
                length += 1
            ans = max(ans, length)
    return ans
```

### C++ 模板

```cpp
vector<vector<string>> groupAnagrams(vector<string>& strs) {
    unordered_map<string, vector<string>> mp;
    for (auto& s : strs) {
        string key = s;
        sort(key.begin(), key.end());
        mp[key].push_back(s);
    }
    vector<vector<string>> ans;
    for (auto& [_, group] : mp) ans.push_back(group);
    return ans;
}

int longestConsecutive(vector<int>& nums) {
    unordered_set<int> s(nums.begin(), nums.end());
    int ans = 0;
    for (int x : s) {
        if (!s.count(x - 1)) {
            int cur = x, len = 1;
            while (s.count(cur + 1)) {
                ++cur;
                ++len;
            }
            ans = max(ans, len);
        }
    }
    return ans;
}
```

### 例题

- `1` Two Sum [E]：值到下标的映射
- `49` Group Anagrams [M]：分组哈希
- `128` Longest Consecutive Sequence [M]：set 判重 + 起点枚举
- `347` Top K Frequent Elements [M]：哈希 + 堆 / 桶

## [P0] 栈、队列、单调栈与单调队列

一类非常高频的“结构化思维”题。会用它的人几分钟写完，不会的人容易卡死。

### 识别信号

- 括号匹配、表达式求值、撤销回退。
- 求下一个更大 / 更小元素、柱状图面积、温度等待天数。
- 滑动窗口最大值 / 最小值，要求 O(n)。

### 核心要点

- 栈适合维护“最近、尚未匹配”的元素。
- 单调栈本质是维护一组候选，元素只进栈出栈一次。
- 单调队列用于滑动窗口极值，队头永远是当前答案。

### 常见坑

- 单调栈要想清楚存下标还是存值，通常存下标更通用。
- 滑动窗口队列里要先弹出过期元素，再加入新元素。
- 注意是严格单调还是非严格单调。

### Python 模板

```python
from collections import deque

def daily_temperatures(temperatures):
    ans = [0] * len(temperatures)
    st = []
    for i, t in enumerate(temperatures):
        while st and temperatures[st[-1]] < t:
            j = st.pop()
            ans[j] = i - j
        st.append(i)
    return ans

def max_sliding_window(nums, k):
    q = deque()
    ans = []
    for i, x in enumerate(nums):
        while q and q[0] <= i - k:
            q.popleft()
        while q and nums[q[-1]] <= x:
            q.pop()
        q.append(i)
        if i >= k - 1:
            ans.append(nums[q[0]])
    return ans
```

### C++ 模板

```cpp
vector<int> dailyTemperatures(vector<int>& temperatures) {
    int n = temperatures.size();
    vector<int> ans(n, 0);
    stack<int> st;
    for (int i = 0; i < n; ++i) {
        while (!st.empty() && temperatures[st.top()] < temperatures[i]) {
            int j = st.top();
            st.pop();
            ans[j] = i - j;
        }
        st.push(i);
    }
    return ans;
}

vector<int> maxSlidingWindow(vector<int>& nums, int k) {
    deque<int> q;
    vector<int> ans;
    for (int i = 0; i < (int)nums.size(); ++i) {
        while (!q.empty() && q.front() <= i - k) q.pop_front();
        while (!q.empty() && nums[q.back()] <= nums[i]) q.pop_back();
        q.push_back(i);
        if (i >= k - 1) ans.push_back(nums[q.front()]);
    }
    return ans;
}
```

### 例题

- `20` Valid Parentheses [E]：基础栈
- `155` Min Stack [M]：辅助栈设计
- `739` Daily Temperatures [M]：单调栈
- `84` Largest Rectangle in Histogram [H]：边界 + 单调栈
- `239` Sliding Window Maximum [H]：单调队列

## [P0] 堆、Top K 与双堆

只要题目提到实时维护最大值 / 最小值 / 第 k 大，优先想堆。

### 识别信号

- 数据流、实时插入、不断查询最大 / 最小 / 中位数。
- 找前 k 大、前 k 小、合并 k 个有序结构。
- 候选集很大，但每次只关心最优几个元素。

### 核心要点

- Python `heapq` 是最小堆；最大堆通常存负数。
- C++ `priority_queue<int>` 默认大根堆；小根堆用 `greater<int>`。
- 流式中位数常用双堆：左边大根堆，右边小根堆。

### 常见坑

- 堆不保证整体有序，只保证堆顶最值。
- 懒删除技巧很常见，但需要额外哈希记录无效元素。
- Top K 题别忘了比较小根堆大小是否超过 k。

### Python 模板

```python
import heapq

def top_k_frequent(nums, k):
    freq = {}
    for x in nums:
        freq[x] = freq.get(x, 0) + 1
    heap = []
    for x, cnt in freq.items():
        heapq.heappush(heap, (cnt, x))
        if len(heap) > k:
            heapq.heappop(heap)
    return [x for _, x in heap]

class MedianFinder:
    def __init__(self):
        self.small = []  # max heap by negative values
        self.large = []  # min heap

    def addNum(self, num):
        heapq.heappush(self.small, -num)
        heapq.heappush(self.large, -heapq.heappop(self.small))
        if len(self.large) > len(self.small):
            heapq.heappush(self.small, -heapq.heappop(self.large))

    def findMedian(self):
        if len(self.small) > len(self.large):
            return -self.small[0]
        return (-self.small[0] + self.large[0]) / 2
```

### C++ 模板

```cpp
vector<int> topKFrequent(vector<int>& nums, int k) {
    unordered_map<int, int> freq;
    for (int x : nums) ++freq[x];
    priority_queue<pair<int, int>, vector<pair<int, int>>, greater<pair<int, int>>> pq;
    for (auto& [x, cnt] : freq) {
        pq.push({cnt, x});
        if ((int)pq.size() > k) pq.pop();
    }
    vector<int> ans;
    while (!pq.empty()) {
        ans.push_back(pq.top().second);
        pq.pop();
    }
    return ans;
}

class MedianFinder {
public:
    priority_queue<int> small;
    priority_queue<int, vector<int>, greater<int>> large;

    void addNum(int num) {
        small.push(num);
        large.push(small.top());
        small.pop();
        if (large.size() > small.size()) {
            small.push(large.top());
            large.pop();
        }
    }

    double findMedian() {
        if (small.size() > large.size()) return small.top();
        return (small.top() + large.top()) / 2.0;
    }
};
```

### 例题

- `215` Kth Largest Element in an Array [M]：堆 / 快速选择
- `347` Top K Frequent Elements [M]：小根堆保留前 k
- `295` Find Median from Data Stream [H]：双堆
- `23` Merge k Sorted Lists [H]：多路归并

## [P0] 链表基础与经典操作

链表题本身不难，但非常考代码细节、指针顺序和 dummy node 的使用习惯。

### 识别信号

- 反转、合并、重排、删除倒数第 k 个节点。
- 判断是否有环、找环入口、中点、相交点。
- 需要原地操作节点，不允许额外数组。

### 核心要点

- 几乎所有链表题都建议先画图。
- dummy node 能统一头节点被修改的情况。
- 快慢指针能解决中点、环、k 步差等问题。

### 常见坑

- 改指针顺序错一步就会断链。
- 反转链表要先保存 `next`。
- 链表排序 / 重排时要注意断开中间节点。

### Python 模板

```python
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def reverse_list(head):
    prev = None
    cur = head
    while cur:
        nxt = cur.next
        cur.next = prev
        prev = cur
        cur = nxt
    return prev

def has_cycle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False
```

### C++ 模板

```cpp
struct ListNode {
    int val;
    ListNode* next;
    ListNode(int x) : val(x), next(nullptr) {}
};

ListNode* reverseList(ListNode* head) {
    ListNode* prev = nullptr;
    while (head) {
        ListNode* nxt = head->next;
        head->next = prev;
        prev = head;
        head = nxt;
    }
    return prev;
}

bool hasCycle(ListNode* head) {
    ListNode* slow = head;
    ListNode* fast = head;
    while (fast && fast->next) {
        slow = slow->next;
        fast = fast->next->next;
        if (slow == fast) return true;
    }
    return false;
}
```

### 例题

- `206` Reverse Linked List [E]：翻转模板
- `141` Linked List Cycle [E]：快慢指针
- `21` Merge Two Sorted Lists [E]：dummy node
- `143` Reorder List [M]：中点 + 翻转 + 合并

## [P0] 二叉树遍历、递归与层序遍历

二叉树题极高频。你要做到看到题就能快速判断是 DFS、BFS 还是树形 DP。

### 识别信号

- 题目要求最大深度、路径和、最近公共祖先、层序输出。
- 节点之间天然有父子关系。
- 解法要在子树信息基础上合并答案。

### 核心要点

- 递归函数要先定义返回值含义。
- 层序遍历通常用队列，DFS 通常用递归或显式栈。
- 树题写法最稳的是：base case -> 递归左右 -> 合并结果。

### 常见坑

- 别把二叉树和 BST 混为一谈。
- 路径题要分清是“从根开始”还是“任意起点任意终点”。
- 递归时返回值和全局答案各自负责什么要想清楚。

### Python 模板

```python
from collections import deque

def preorder(root):
    ans = []

    def dfs(node):
        if not node:
            return
        ans.append(node.val)
        dfs(node.left)
        dfs(node.right)

    dfs(root)
    return ans

def level_order(root):
    if not root:
        return []
    q = deque([root])
    ans = []
    while q:
        level = []
        for _ in range(len(q)):
            node = q.popleft()
            level.append(node.val)
            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)
        ans.append(level)
    return ans
```

### C++ 模板

```cpp
void preorder(TreeNode* root, vector<int>& ans) {
    if (!root) return;
    ans.push_back(root->val);
    preorder(root->left, ans);
    preorder(root->right, ans);
}

vector<vector<int>> levelOrder(TreeNode* root) {
    vector<vector<int>> ans;
    if (!root) return ans;
    queue<TreeNode*> q;
    q.push(root);
    while (!q.empty()) {
        int sz = q.size();
        vector<int> level;
        while (sz--) {
            auto* node = q.front();
            q.pop();
            level.push_back(node->val);
            if (node->left) q.push(node->left);
            if (node->right) q.push(node->right);
        }
        ans.push_back(level);
    }
    return ans;
}
```

### 例题

- `102` Binary Tree Level Order Traversal [M]：层序模板
- `104` Maximum Depth of Binary Tree [E]：DFS 基础
- `226` Invert Binary Tree [E]：递归交换
- `236` Lowest Common Ancestor of a Binary Tree [M]：树上递归定义
- `124` Binary Tree Maximum Path Sum [H]：树形 DP

## [P1] BST、平衡树与红黑树

BST 与平衡树是“有序数据结构”的核心。红黑树在面试中更常被问概念，而不是完整手写实现。

### 识别信号

- 需要有序插入、删除、查询第 k 小、前驱后继。
- 需要在 O(log n) 内维护一个动态有序集合。
- 被追问 `map/set` 与 `unordered_map/set` 的差异。

### 核心要点

- 普通 BST 最坏会退化成链表，平衡树保证 O(log n)。
- 红黑树核心是颜色约束 + 旋转 + 染色，工程上比 AVL 更常见。
- 常见实现里 `std::map / std::set` 往往是红黑树，但这是实现细节，不是标准硬性要求。
- 面试里更常考：BST 性质、验证、增删查、迭代器、中序有序。

### 常见坑

- BST 题要注意严格小于和小于等于的区别。
- 红黑树从零手写代价大，优先掌握性质和旋转思想。
- 别把堆和 BST 搞混：堆只保证局部序，BST 保证中序有序。

### Python 模板

```python
def is_valid_bst(root):
    def dfs(node, lo, hi):
        if not node:
            return True
        if not (lo < node.val < hi):
            return False
        return dfs(node.left, lo, node.val) and dfs(node.right, node.val, hi)

    return dfs(root, float("-inf"), float("inf"))

# 红黑树更常考概念：
# 1. 节点红或黑
# 2. 根为黑
# 3. 红节点不能有红孩子
# 4. 任一节点到所有叶子空节点的黑高相同
# 5. 插入删除通过旋转 + 染色维持平衡
```

### C++ 模板

```cpp
bool isValidBST(TreeNode* root, long long lo = LLONG_MIN, long long hi = LLONG_MAX) {
    if (!root) return true;
    if (!(lo < root->val && root->val < hi)) return false;
    return isValidBST(root->left, lo, root->val)
        && isValidBST(root->right, root->val, hi);
}

struct RBNode {
    int key;
    bool red;
    RBNode *left, *right, *parent;
};

void leftRotate(RBNode*& root, RBNode* x) {
    RBNode* y = x->right;
    x->right = y->left;
    if (y->left) y->left->parent = x;
    y->parent = x->parent;
    if (!x->parent) root = y;
    else if (x == x->parent->left) x->parent->left = y;
    else x->parent->right = y;
    y->left = x;
    x->parent = y;
}
```

### 例题

- `98` Validate Binary Search Tree [M]：BST 定义
- `230` Kth Smallest Element in a BST [M]：中序遍历
- `235` Lowest Common Ancestor of a Binary Search Tree [M]：利用有序性
- `1206` Design Skiplist [H]：跳表作为平衡树替代设计题

## [P1] Trie、字典树与 XOR Trie

字符串前缀检索和位运算异或最大值的常见武器。

### 识别信号

- 题目涉及单词前缀、词典匹配、自动补全。
- 需要高效判断某前缀是否存在。
- 求与某数异或结果最大，通常想到 bitwise trie。

### 核心要点

- 每个节点代表一个前缀，边代表字符 / 二进制位。
- 字符串 Trie 常用于搜索和前缀统计。
- 异或 Trie 通常从高位到低位贪心走相反位。

### 常见坑

- Trie 容易写得很占空间，工程里常要压缩。
- 字符串匹配题经常要在 Trie 基础上配合 DFS / 回溯。
- 注意大小写、字符集和结束标记。

### Python 模板

```python
class TrieNode:
    def __init__(self):
        self.children = {}
        self.end = False

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        node = self.root
        for ch in word:
            node = node.children.setdefault(ch, TrieNode())
        node.end = True

    def search(self, word):
        node = self.root
        for ch in word:
            if ch not in node.children:
                return False
            node = node.children[ch]
        return node.end

    def startsWith(self, prefix):
        node = self.root
        for ch in prefix:
            if ch not in node.children:
                return False
            node = node.children[ch]
        return True
```

### C++ 模板

```cpp
struct TrieNode {
    TrieNode* child[26] = {};
    bool end = false;
};

class Trie {
public:
    TrieNode* root = new TrieNode();

    void insert(const string& word) {
        TrieNode* node = root;
        for (char ch : word) {
            int idx = ch - 'a';
            if (!node->child[idx]) node->child[idx] = new TrieNode();
            node = node->child[idx];
        }
        node->end = true;
    }

    bool search(const string& word) {
        TrieNode* node = root;
        for (char ch : word) {
            int idx = ch - 'a';
            if (!node->child[idx]) return false;
            node = node->child[idx];
        }
        return node->end;
    }
};
```

### 例题

- `208` Implement Trie (Prefix Tree) [M]：Trie 基础模板
- `211` Design Add and Search Words Data Structure [M]：Trie + DFS
- `212` Word Search II [H]：Trie + 回溯剪枝
- `421` Maximum XOR of Two Numbers in an Array [M]：XOR Trie

## [P0] 回溯、DFS 与分治搜索

回溯题的本质是“枚举一棵决策树”，关键在于状态设计、撤销操作和剪枝。

### 识别信号

- 所有子集、排列、组合、路径枚举。
- N 皇后、括号生成、切割、分配等搜索问题。
- 题目规模不大，但需要遍历所有可能方案。

### 核心要点

- 回溯模板：选择 -> 递归 -> 撤销选择。
- 排列题常用 `used` 数组；组合题常用 `start` 控制起点。
- 排序后剪枝能明显降低分支数。

### 常见坑

- 别忘了撤销现场。
- 去重题通常需要先排序，然后跳过同层重复。
- 面试时要先说清楚状态、终止条件和剪枝策略。

### Python 模板

```python
def permute(nums):
    ans = []
    path = []
    used = [False] * len(nums)

    def dfs():
        if len(path) == len(nums):
            ans.append(path[:])
            return
        for i, x in enumerate(nums):
            if used[i]:
                continue
            used[i] = True
            path.append(x)
            dfs()
            path.pop()
            used[i] = False

    dfs()
    return ans
```

### C++ 模板

```cpp
void dfs(vector<int>& nums, vector<int>& path, vector<int>& used, vector<vector<int>>& ans) {
    if (path.size() == nums.size()) {
        ans.push_back(path);
        return;
    }
    for (int i = 0; i < (int)nums.size(); ++i) {
        if (used[i]) continue;
        used[i] = 1;
        path.push_back(nums[i]);
        dfs(nums, path, used, ans);
        path.pop_back();
        used[i] = 0;
    }
}
```

### 例题

- `46` Permutations [M]：排列回溯
- `78` Subsets [M]：子集回溯
- `39` Combination Sum [M]：组合 + 剪枝
- `51` N-Queens [H]：约束搜索
- `79` Word Search [M]：二维 DFS

## [P1] 贪心与区间问题

很多题不是 DP，而是“证明局部最优能导向全局最优”。

### 识别信号

- 要求最少区间数、最多不重叠数、能否到达终点。
- 每步只需选当前最优选择。
- 题目常与排序后的区间处理结合出现。

### 核心要点

- 贪心最关键的是证明，不是写代码。
- 区间题常见套路：按起点排序合并、按终点排序选最多。
- 如果贪心写不出来，再想 DP 或图论。

### 常见坑

- 很多题看起来像贪心，实则需要 DP。
- 跳跃游戏、加油站要解释为什么局部策略成立。
- 区间端点是否闭合要一致。

### Python 模板

```python
def merge(intervals):
    intervals.sort()
    ans = []
    for l, r in intervals:
        if not ans or ans[-1][1] < l:
            ans.append([l, r])
        else:
            ans[-1][1] = max(ans[-1][1], r)
    return ans

def can_jump(nums):
    farthest = 0
    for i, step in enumerate(nums):
        if i > farthest:
            return False
        farthest = max(farthest, i + step)
    return True
```

### C++ 模板

```cpp
vector<vector<int>> merge(vector<vector<int>>& intervals) {
    sort(intervals.begin(), intervals.end());
    vector<vector<int>> ans;
    for (auto& it : intervals) {
        if (ans.empty() || ans.back()[1] < it[0]) ans.push_back(it);
        else ans.back()[1] = max(ans.back()[1], it[1]);
    }
    return ans;
}

bool canJump(vector<int>& nums) {
    int farthest = 0;
    for (int i = 0; i < (int)nums.size(); ++i) {
        if (i > farthest) return false;
        farthest = max(farthest, i + nums[i]);
    }
    return true;
}
```

### 例题

- `55` Jump Game [M]：最远可达贪心
- `45` Jump Game II [M]：分层贪心
- `435` Non-overlapping Intervals [M]：按终点排序
- `763` Partition Labels [M]：边界贪心
- `134` Gas Station [M]：可行起点推导

## [P0] 图遍历：DFS、BFS 与网格图

图题第一步永远是建模：点是什么、边是什么、有向还是无向、权重有没有。

### 识别信号

- 岛屿、连通块、社交关系、依赖关系、最短步数。
- 网格题可把每个格子视为节点。
- 要求最少步数，多半先想 BFS。

### 核心要点

- 无权最短路优先 BFS；只是遍历连通块则 DFS/BFS 都行。
- 图的存储以邻接表最常见。
- 网格 BFS / DFS 重点在方向数组和 visited。

### 常见坑

- 无向图建边要双向。
- BFS 访问标记最好在入队时做，避免重复入队。
- 递归 DFS 在 Python 里可能爆栈，必要时改显式栈。

### Python 模板

```python
from collections import deque

def bfs_shortest_path(graph, start):
    dist = {start: 0}
    q = deque([start])
    while q:
        u = q.popleft()
        for v in graph[u]:
            if v not in dist:
                dist[v] = dist[u] + 1
                q.append(v)
    return dist

def num_islands(grid):
    m, n = len(grid), len(grid[0])

    def dfs(i, j):
        if i < 0 or i >= m or j < 0 or j >= n or grid[i][j] != "1":
            return
        grid[i][j] = "0"
        dfs(i + 1, j)
        dfs(i - 1, j)
        dfs(i, j + 1)
        dfs(i, j - 1)

    ans = 0
    for i in range(m):
        for j in range(n):
            if grid[i][j] == "1":
                ans += 1
                dfs(i, j)
    return ans
```

### C++ 模板

```cpp
vector<int> bfsShortestPath(vector<vector<int>>& graph, int start) {
    int n = graph.size();
    vector<int> dist(n, -1);
    queue<int> q;
    dist[start] = 0;
    q.push(start);
    while (!q.empty()) {
        int u = q.front();
        q.pop();
        for (int v : graph[u]) {
            if (dist[v] == -1) {
                dist[v] = dist[u] + 1;
                q.push(v);
            }
        }
    }
    return dist;
}
```

### 例题

- `200` Number of Islands [M]：网格 DFS / BFS
- `133` Clone Graph [M]：图遍历 + 拷贝
- `994` Rotting Oranges [M]：多源 BFS
- `127` Word Ladder [H]：图建模 + BFS

## [P1] 拓扑排序与 DAG

依赖关系题几乎都能抽象成 DAG。无环时才能有拓扑序。

### 识别信号

- 先修课、依赖、编译顺序、任务调度。
- 题目要判断图中是否有环。
- 边有方向，且语义是“必须先做 A 才能做 B”。

### 核心要点

- Kahn 算法：统计入度，把入度为 0 的点入队。
- DFS 拓扑排序本质上是后序逆序。
- DAG 上很多题可以转成 DP。

### 常见坑

- 有向图和无向图的建图方式不同。
- 课程表 II 要输出顺序；课程表 I 只要判断可行。
- 矩阵中的严格递增路径也可视作 DAG。

### Python 模板

```python
from collections import deque

def topo_sort(n, edges):
    graph = [[] for _ in range(n)]
    indeg = [0] * n
    for u, v in edges:
        graph[u].append(v)
        indeg[v] += 1
    q = deque(i for i in range(n) if indeg[i] == 0)
    order = []
    while q:
        u = q.popleft()
        order.append(u)
        for v in graph[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                q.append(v)
    return order if len(order) == n else []
```

### C++ 模板

```cpp
vector<int> topoSort(int n, vector<pair<int, int>>& edges) {
    vector<vector<int>> g(n);
    vector<int> indeg(n, 0);
    for (auto [u, v] : edges) {
        g[u].push_back(v);
        ++indeg[v];
    }
    queue<int> q;
    for (int i = 0; i < n; ++i) if (indeg[i] == 0) q.push(i);
    vector<int> order;
    while (!q.empty()) {
        int u = q.front();
        q.pop();
        order.push_back(u);
        for (int v : g[u]) {
            if (--indeg[v] == 0) q.push(v);
        }
    }
    if ((int)order.size() != n) return {};
    return order;
}
```

### 例题

- `207` Course Schedule [M]：判环
- `210` Course Schedule II [M]：输出拓扑序
- `269` Alien Dictionary [H]：建图 + 字典序
- `329` Longest Increasing Path in a Matrix [H]：DAG 思维

## [P1] 并查集、连通块与最小生成树

并查集非常适合处理动态连通性；Kruskal 算法几乎离不开它。

### 识别信号

- 连通块合并、朋友圈、冗余边、岛屿动态合并。
- 最小生成树、边按权值排序后逐步选择。
- 需要快速回答两个点是否属于同一集合。

### 核心要点

- 核心优化是路径压缩 + 按秩 / 按大小合并。
- Kruskal：边排序，从小到大尝试加入，不成环就选。
- 并查集本身不适合回答复杂路径信息，但判断联通很强。

### 常见坑

- find 写成递归时别忘了路径压缩。
- 编号从 0 还是从 1 要统一。
- MST 的图通常是无向图。

### Python 模板

```python
class DSU:
    def __init__(self, n):
        self.parent = list(range(n))
        self.size = [1] * n

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.size[ra] < self.size[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        self.size[ra] += self.size[rb]
        return True
```

### C++ 模板

```cpp
struct DSU {
    vector<int> p, sz;
    DSU(int n) : p(n), sz(n, 1) {
        iota(p.begin(), p.end(), 0);
    }
    int find(int x) {
        if (p[x] != x) p[x] = find(p[x]);
        return p[x];
    }
    bool unite(int a, int b) {
        a = find(a), b = find(b);
        if (a == b) return false;
        if (sz[a] < sz[b]) swap(a, b);
        p[b] = a;
        sz[a] += sz[b];
        return true;
    }
};
```

### 例题

- `547` Number of Provinces [M]：并查集 / DFS 都可
- `684` Redundant Connection [M]：成环检测
- `721` Accounts Merge [M]：合并集合
- `1584` Min Cost to Connect All Points [M]：Kruskal / Prim

## [P1] 最短路：Dijkstra、0-1 BFS、Bellman-Ford、Floyd

图上最短路是经典高频追问点，尤其是 Dijkstra 和无权 BFS 的区别必须清楚。

### 识别信号

- 边有权值，需要从起点到终点最小代价。
- 无权图求最少步数，优先 BFS。
- 边权只有 0/1，可考虑 0-1 BFS。

### 核心要点

- Dijkstra 适合非负边权。
- Bellman-Ford 能处理负权边，还能检测负环，但更慢。
- Floyd 适合点少、需要全源最短路。
- 0-1 BFS 用 deque，把 0 权边放队首，1 权边放队尾。

### 常见坑

- Dijkstra 不能直接处理负权边。
- 堆优化 Dijkstra 弹出的状态可能是旧状态，要跳过。
- 图存成邻接表更自然：`g[u] = [(v, w), ...]`。

### Python 模板

```python
import heapq

def dijkstra(n, graph, start):
    dist = [float("inf")] * n
    dist[start] = 0
    heap = [(0, start)]
    while heap:
        d, u = heapq.heappop(heap)
        if d != dist[u]:
            continue
        for v, w in graph[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                heapq.heappush(heap, (nd, v))
    return dist
```

### C++ 模板

```cpp
vector<long long> dijkstra(int n, vector<vector<pair<int, int>>>& g, int start) {
    const long long INF = 4e18;
    vector<long long> dist(n, INF);
    priority_queue<pair<long long, int>, vector<pair<long long, int>>, greater<pair<long long, int>>> pq;
    dist[start] = 0;
    pq.push({0, start});
    while (!pq.empty()) {
        auto [d, u] = pq.top();
        pq.pop();
        if (d != dist[u]) continue;
        for (auto [v, w] : g[u]) {
            if (dist[v] > d + w) {
                dist[v] = d + w;
                pq.push({dist[v], v});
            }
        }
    }
    return dist;
}
```

### 例题

- `743` Network Delay Time [M]：Dijkstra 基础
- `787` Cheapest Flights Within K Stops [M]：Bellman-Ford / 分层最短路
- `1091` Shortest Path in Binary Matrix [M]：无权 BFS
- `1631` Path With Minimum Effort [M]：最短路 / 并查集 / 二分

## [P2] 树上算法：LCA、直径、二叉提升与树形 DP

如果面试官开始追问树的更深层技巧，这一块就是加分区。

### 识别信号

- 多次询问两个节点的公共祖先。
- 树上最长路径、子树信息、换根统计。
- 节点间路径相关的高级问题。

### 核心要点

- LCA 可用二叉提升，预处理 O(n log n)，查询 O(log n)。
- 树直径可以两次 DFS / BFS，也可以树形 DP。
- 树形 DP 核心是定义每个节点向父亲返回什么。

### 常见坑

- 树也是图，建边通常是双向的，但 DFS 要传父节点避免回头。
- LCA 预处理深度和祖先表时边界很多。
- 树形 DP 要区分局部返回值和全局答案。

### Python 模板

```python
def tree_diameter(graph):
    def bfs(start):
        from collections import deque
        q = deque([start])
        dist = {start: 0}
        last = start
        while q:
            u = q.popleft()
            last = u
            for v in graph[u]:
                if v not in dist:
                    dist[v] = dist[u] + 1
                    q.append(v)
        return last, dist[last]

    a, _ = bfs(0)
    _, diameter = bfs(a)
    return diameter
```

### C++ 模板

```cpp
vector<vector<int>> up;
vector<int> depth;

void dfs(int u, int p, const vector<vector<int>>& g) {
    up[0][u] = p;
    for (int k = 1; k < (int)up.size(); ++k) {
        up[k][u] = up[k - 1][u] == -1 ? -1 : up[k - 1][up[k - 1][u]];
    }
    for (int v : g[u]) {
        if (v == p) continue;
        depth[v] = depth[u] + 1;
        dfs(v, u, g);
    }
}
```

### 例题

- `543` Diameter of Binary Tree [E]：树直径 / 树形 DP
- `1483` Kth Ancestor of a Tree Node [H]：二叉提升
- `337` House Robber III [M]：树形 DP
- `1245` Tree Diameter [M]：两次 BFS / DFS

## [P0] 动态规划入门：线性 DP 与网格 DP

DP 是面试必考大项。最重要的是能把问题拆成状态、转移和初始化。

### 识别信号

- 最优值、方案数、可行性，且存在重叠子问题。
- 当前答案依赖前面若干状态。
- 暴力搜索能写，但会重复计算。

### 核心要点

- 先定义 `dp[i]` / `dp[i][j]` 的含义，再写转移。
- 初始条件、遍历顺序、状态压缩都很关键。
- 记忆化搜索和自底向上 DP 本质一致。

### 常见坑

- 状态定义模糊，转移就会全错。
- 遍历顺序必须和依赖关系一致。
- 很多题可以压缩空间，但先写对比写省更重要。

### Python 模板

```python
def climb_stairs(n):
    if n <= 2:
        return n
    a, b = 1, 2
    for _ in range(3, n + 1):
        a, b = b, a + b
    return b

def unique_paths(m, n):
    dp = [1] * n
    for _ in range(1, m):
        for j in range(1, n):
            dp[j] += dp[j - 1]
    return dp[-1]
```

### C++ 模板

```cpp
int climbStairs(int n) {
    if (n <= 2) return n;
    int a = 1, b = 2;
    for (int i = 3; i <= n; ++i) {
        int c = a + b;
        a = b;
        b = c;
    }
    return b;
}

int uniquePaths(int m, int n) {
    vector<int> dp(n, 1);
    for (int i = 1; i < m; ++i) {
        for (int j = 1; j < n; ++j) {
            dp[j] += dp[j - 1];
        }
    }
    return dp.back();
}
```

### 例题

- `70` Climbing Stairs [E]：最基础线性 DP
- `198` House Robber [M]：打家劫舍模板
- `62` Unique Paths [M]：网格 DP
- `746` Min Cost Climbing Stairs [E]：状态压缩

## [P1] 背包、LIS、字符串 DP、区间 DP 与数位 DP

这部分是中高级 DP 的核心集合，常常决定你能不能过 harder 的面试题。

### 识别信号

- 选或不选、容量限制、方案数统计，优先想背包。
- 最长递增子序列、编辑距离、最长公共子序列是序列 / 字符串 DP。
- 括号、回文、戳气球等常见区间 DP。
- 按位枚举数字并带限制，通常是数位 DP。

### 核心要点

- 0/1 背包倒序遍历，完全背包正序遍历。
- LIS 可用 O(n log n) 贪心 + 二分优化。
- LCS / 编辑距离是双串 DP 的基础模板。
- 区间 DP 常按区间长度递增枚举。
- 数位 DP 关键是 `pos / tight / started / mask` 这类状态。

### 常见坑

- 背包题最容易把正序和倒序写反。
- LIS 的二分优化模板要会解释 `tails` 数组含义。
- 区间 DP 的循环顺序错误会直接导致未定义状态。

### Python 模板

```python
from bisect import bisect_left

def lis(nums):
    tails = []
    for x in nums:
        i = bisect_left(tails, x)
        if i == len(tails):
            tails.append(x)
        else:
            tails[i] = x
    return len(tails)

def zero_one_knapsack(nums, target):
    dp = [False] * (target + 1)
    dp[0] = True
    for x in nums:
        for j in range(target, x - 1, -1):
            dp[j] = dp[j] or dp[j - x]
    return dp[target]
```

### C++ 模板

```cpp
int lengthOfLIS(vector<int>& nums) {
    vector<int> tails;
    for (int x : nums) {
        auto it = lower_bound(tails.begin(), tails.end(), x);
        if (it == tails.end()) tails.push_back(x);
        else *it = x;
    }
    return tails.size();
}

bool zeroOneKnapsack(vector<int>& nums, int target) {
    vector<int> dp(target + 1, 0);
    dp[0] = 1;
    for (int x : nums) {
        for (int j = target; j >= x; --j) {
            dp[j] = dp[j] || dp[j - x];
        }
    }
    return dp[target];
}
```

### 例题

- `322` Coin Change [M]：完全背包 / 最短路思维
- `416` Partition Equal Subset Sum [M]：0/1 背包
- `300` Longest Increasing Subsequence [M]：LIS
- `1143` Longest Common Subsequence [M]：字符串 DP
- `72` Edit Distance [H]：经典编辑距离
- `312` Burst Balloons [H]：区间 DP
- `233` Number of Digit One [H]：数位 DP

## [P2] Fenwick 树、线段树与懒标记

面试里不一定必问，但一旦问到就是非常强的区分项。

### 识别信号

- 频繁单点修改 + 前缀 / 区间查询。
- 区间修改 + 区间查询。
- 需要比前缀和更动态的数据结构。

### 核心要点

- Fenwick 树适合前缀和、单点更新，代码短、好写。
- 线段树更通用，可维护区间最值、区间和、懒标记。
- 很多面试里只要求你说思路或写 Fenwick 树。

### 常见坑

- 树状数组通常使用 1-based index。
- 线段树区间边界和 mid 分裂最容易出错。
- 懒标记别忘了 pushdown / pushup。

### Python 模板

```python
class Fenwick:
    def __init__(self, n):
        self.n = n
        self.bit = [0] * (n + 1)

    def add(self, i, delta):
        while i <= self.n:
            self.bit[i] += delta
            i += i & -i

    def query(self, i):
        s = 0
        while i > 0:
            s += self.bit[i]
            i -= i & -i
        return s

    def range_sum(self, l, r):
        return self.query(r) - self.query(l - 1)
```

### C++ 模板

```cpp
struct Fenwick {
    int n;
    vector<long long> bit;
    Fenwick(int n) : n(n), bit(n + 1, 0) {}
    void add(int i, long long delta) {
        for (; i <= n; i += i & -i) bit[i] += delta;
    }
    long long query(int i) {
        long long s = 0;
        for (; i > 0; i -= i & -i) s += bit[i];
        return s;
    }
    long long rangeSum(int l, int r) {
        return query(r) - query(l - 1);
    }
};
```

### 例题

- `307` Range Sum Query - Mutable [M]：树状数组 / 线段树
- `315` Count of Smaller Numbers After Self [H]：离散化 + 树状数组
- `327` Count of Range Sum [H]：前缀和 + 树状结构
- `729` My Calendar I [M]：有序集合 / 线段树思维

## [P2] 字符串算法：KMP、Z、滚动哈希与 Manacher

不是每轮都考，但如果你会，很多字符串 hard 题会立刻降维。

### 识别信号

- 模式串匹配、重复子串、最长回文、最长重复子串。
- 暴力比较所有子串明显太慢。
- 题目围绕前后缀、border、重复结构展开。

### 核心要点

- KMP 核心是 `next / lps` 数组，避免匹配失败后回退主串。
- Z 算法也很适合处理前缀匹配。
- 滚动哈希适合子串去重、二分答案。
- Manacher 是线性时间最长回文子串算法，面试知道思路即可。

### 常见坑

- KMP 最容易错的是 `lps` 的构造。
- 滚动哈希要小心冲突，可双哈希降低风险。
- 面试如果时间不够，先给出更易写的 O(n^2) 再优化也可以。

### Python 模板

```python
def build_lps(pattern):
    lps = [0] * len(pattern)
    j = 0
    for i in range(1, len(pattern)):
        while j > 0 and pattern[i] != pattern[j]:
            j = lps[j - 1]
        if pattern[i] == pattern[j]:
            j += 1
        lps[i] = j
    return lps

def kmp_search(text, pattern):
    lps = build_lps(pattern)
    j = 0
    for i, ch in enumerate(text):
        while j > 0 and ch != pattern[j]:
            j = lps[j - 1]
        if ch == pattern[j]:
            j += 1
        if j == len(pattern):
            return i - j + 1
    return -1
```

### C++ 模板

```cpp
vector<int> buildLps(const string& p) {
    vector<int> lps(p.size(), 0);
    for (int i = 1, j = 0; i < (int)p.size(); ++i) {
        while (j > 0 && p[i] != p[j]) j = lps[j - 1];
        if (p[i] == p[j]) ++j;
        lps[i] = j;
    }
    return lps;
}

int kmpSearch(const string& s, const string& p) {
    auto lps = buildLps(p);
    for (int i = 0, j = 0; i < (int)s.size(); ++i) {
        while (j > 0 && s[i] != p[j]) j = lps[j - 1];
        if (s[i] == p[j]) ++j;
        if (j == (int)p.size()) return i - j + 1;
    }
    return -1;
}
```

### 例题

- `28` Find the Index of the First Occurrence in a String [E]：KMP 入门
- `459` Repeated Substring Pattern [E]：前后缀性质
- `214` Shortest Palindrome [H]：KMP / 哈希
- `1044` Longest Duplicate Substring [H]：二分 + 哈希
- `5` Longest Palindromic Substring [M]：中心扩展 / Manacher

## [P1] 位运算、组合枚举与数学基础

位运算和基础数论是高性价比知识点，很多题会突然因为它而大幅简化。

### 识别信号

- 状态可以用是否选择来表示。
- 要求高效处理奇偶、bit 个数、异或、子集枚举。
- 题目有大指数、取模、质数、最大公约数。

### 核心要点

- lowbit: `x & -x`；枚举子集：`sub = (sub - 1) & mask`。
- 快速幂是模运算必备。
- gcd / lcm / 筛法是常用数学工具。
- 很多回溯题也能转成 bitmask DP。

### 常见坑

- 注意位运算优先级，括号别省。
- 取模乘法要注意溢出。
- C++ 左移位数别超过类型宽度。

### Python 模板

```python
def fast_pow(a, n, mod):
    ans = 1
    a %= mod
    while n:
        if n & 1:
            ans = ans * a % mod
        a = a * a % mod
        n >>= 1
    return ans

def count_bits(n):
    dp = [0] * (n + 1)
    for i in range(1, n + 1):
        dp[i] = dp[i >> 1] + (i & 1)
    return dp
```

### C++ 模板

```cpp
long long fastPow(long long a, long long n, long long mod) {
    long long ans = 1 % mod;
    a %= mod;
    while (n) {
        if (n & 1) ans = ans * a % mod;
        a = a * a % mod;
        n >>= 1;
    }
    return ans;
}

vector<int> countBits(int n) {
    vector<int> dp(n + 1, 0);
    for (int i = 1; i <= n; ++i) {
        dp[i] = dp[i >> 1] + (i & 1);
    }
    return dp;
}
```

### 例题

- `136` Single Number [E]：异或
- `191` Number of 1 Bits [E]：bit 技巧
- `338` Counting Bits [E]：位 DP
- `50` Pow(x, n) [M]：快速幂
- `204` Count Primes [M]：埃氏筛

## [P1] 设计题数据结构：LRU、LFU、Min Stack、RandomizedSet

大厂非常爱问“设计一个支持若干操作且复杂度满足要求的数据结构”。

### 识别信号

- 题目明确要求多种操作都是 O(1) 或 O(log n)。
- 需要维护最近最少使用、出现频次、随机访问。
- 需要把多个基础结构组合起来。

### 核心要点

- LRU = 哈希表 + 双向链表。
- RandomizedSet = 数组 + 哈希表记录下标。
- LFU 比 LRU 更复杂，常用 `freq -> 双向链表` 分层维护。

### 常见坑

- 设计题最容易漏边界：容量为 0、重复插入、删除尾节点。
- 别只会背代码，要会解释为什么复杂度成立。
- 双向链表搭配 dummy head/tail 会稳很多。

### Python 模板

```python
class Node:
    def __init__(self, key=0, val=0):
        self.key = key
        self.val = val
        self.prev = None
        self.next = None

class LRUCache:
    def __init__(self, capacity):
        self.cap = capacity
        self.mp = {}
        self.head = Node()
        self.tail = Node()
        self.head.next = self.tail
        self.tail.prev = self.head

    def _remove(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev

    def _push_front(self, node):
        node.next = self.head.next
        node.prev = self.head
        self.head.next.prev = node
        self.head.next = node

    def get(self, key):
        if key not in self.mp:
            return -1
        node = self.mp[key]
        self._remove(node)
        self._push_front(node)
        return node.val

    def put(self, key, value):
        if key in self.mp:
            node = self.mp[key]
            node.val = value
            self._remove(node)
            self._push_front(node)
            return
        node = Node(key, value)
        self.mp[key] = node
        self._push_front(node)
        if len(self.mp) > self.cap:
            victim = self.tail.prev
            self._remove(victim)
            del self.mp[victim.key]
```

### C++ 模板

```cpp
class LRUCache {
    int cap;
    list<pair<int, int>> dll;
    unordered_map<int, list<pair<int, int>>::iterator> pos;
public:
    LRUCache(int capacity) : cap(capacity) {}

    int get(int key) {
        if (!pos.count(key)) return -1;
        auto it = pos[key];
        int value = it->second;
        dll.splice(dll.begin(), dll, it);
        return value;
    }

    void put(int key, int value) {
        if (pos.count(key)) {
            auto it = pos[key];
            it->second = value;
            dll.splice(dll.begin(), dll, it);
            return;
        }
        dll.push_front({key, value});
        pos[key] = dll.begin();
        if ((int)dll.size() > cap) {
            auto last = dll.back();
            pos.erase(last.first);
            dll.pop_back();
        }
    }
};
```

### 例题

- `146` LRU Cache [M]：哈希 + 双向链表
- `380` Insert Delete GetRandom O(1) [M]：数组 + 哈希
- `460` LFU Cache [H]：多层链表 / 哈希
- `155` Min Stack [M]：辅助结构设计

## 低频但可能加分的主题

- 强连通分量（Kosaraju / Tarjan）：少数图论面试会追问。
- 桥与割点：偏图论进阶，面试偶尔加分。
- 最大流 / 最小割：通用软件岗相对低频，但图算法岗可能考。
- Treap / 跳表 / B 树：系统、数据库、存储相关岗位更值得补。
- 计算几何：通用互联网面试低频，可放最后。

## 参考资源

- [LeetCode Top Interview 150](https://leetcode.com/studyplan/top-interview-150/)：确认大厂面试高频题型覆盖范围与题目风格。
- [LeetCode 75](https://leetcode.com/studyplan/leetcode-75/)：补充数组、图、堆、DP 等常见中频模式。
- [LeetCode Interview Crash Course: Data Structures and Algorithms](https://leetcode.com/studyplan/data-structure-and-algorithm/)：对齐“面试导向”的算法主题清单。
- [OI Wiki](https://oi-wiki.org/)：补全竞赛/面试都常见的数据结构与算法知识图谱。
- [cp-algorithms](https://cp-algorithms.com/)：校对图论、数据结构、字符串算法、DP 进阶主题。
- [Python docs - heapq](https://docs.python.org/3/library/heapq.html)：核对 Python 堆的语义与常用接口。
- [Python docs - collections](https://docs.python.org/3/library/collections.html)：核对 deque / Counter 等常用容器。
- [cppreference - std::vector](https://en.cppreference.com/w/cpp/container/vector)：核对 C++ vector 的定位和用法。
- [cppreference - std::map](https://en.cppreference.com/w/cpp/container/map)：核对有序映射的复杂度，并注明常见实现为红黑树。
- [cppreference - std::priority_queue](https://en.cppreference.com/w/cpp/container/priority_queue)：核对 C++ 堆接口与默认行为。
