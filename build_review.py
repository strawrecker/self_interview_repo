from __future__ import annotations

from datetime import date
from html import escape
from pathlib import Path
from textwrap import dedent


ROOT = Path(__file__).resolve().parent
OUTPUT_MD = ROOT / "ALGORITHM_REVIEW.md"
OUTPUT_HTML = ROOT / "index.html"
OUTPUT_SOURCES = ROOT / "sources" / "research_20260314_algorithm_interview_review.md"


def code(text: str) -> str:
    return dedent(text).strip()


TITLE = "互联网大厂算法面试复习总表"
SUBTITLE = "面向 Python + C++ / STL 的一站式复习资料：题型、模板、识别信号、例题与高频数据结构。"


USAGE_GUIDE = [
    "先从 P0 主题开始：数组、排序、二分、哈希、栈队列、树、图、DP。",
    "每个主题先看“识别信号”，再抄一遍模板，最后刷 2 到 4 道例题。",
    "Python 重点熟悉 list / dict / set / deque / heapq / bisect；C++ 重点熟悉 vector / string / unordered_map / map / set / priority_queue。",
    "如果时间紧，只保留 P0 + P1；如果时间够，再补 P2 的红黑树、线段树、数位 DP、KMP/哈希等进阶内容。",
]


ROADMAP = [
    {
        "phase": "第 1 轮：找回手感",
        "focus": "排序、二分、双指针、滑动窗口、哈希、栈队列、链表",
        "goal": "把 P0 模板写到不看资料也能默写。",
    },
    {
        "phase": "第 2 轮：补核心中级题",
        "focus": "树、图遍历、拓扑排序、并查集、最短路、基础 DP",
        "goal": "看到题能先判断属于哪种模式。",
    },
    {
        "phase": "第 3 轮：冲击中高频难点",
        "focus": "背包、LIS、树形 DP、Trie、堆、设计题、字符串算法",
        "goal": "能解释复杂度、边界和为什么这样设计。",
    },
    {
        "phase": "第 4 轮：模拟面试",
        "focus": "口述思路、手写代码、跑样例、分析复杂度、补测试用例",
        "goal": "把“会做”升级成“能在白板/在线编译器里稳定写对”。",
    },
]


COMPLEXITY_ROWS = [
    ("数组 / vector 随机访问", "O(1)", "O(1)", "插入中间是 O(n)"),
    ("链表已知节点插删", "O(1)", "O(1)", "但查找仍是 O(n)"),
    ("哈希表 dict / unordered_map", "均摊 O(1)", "均摊 O(1)", "最坏会退化"),
    ("平衡树 map / set", "O(log n)", "O(log n)", "有序、支持前驱后继"),
    ("堆 heapq / priority_queue", "top O(1)", "push/pop O(log n)", "适合 Top K"),
    ("队列 / deque 两端", "O(1)", "O(1)", "滑动窗口常用"),
    ("并查集", "近似 O(1)", "近似 O(1)", "路径压缩 + 按秩合并"),
    ("线段树", "O(log n)", "O(log n)", "区间查询 / 区间修改"),
    ("二分查找", "O(log n)", "-", "前提通常是单调性"),
    ("图 DFS / BFS", "O(V + E)", "-", "邻接表比邻接矩阵更常用"),
]


PYTHON_LIBS = [
    ("list", "动态数组 / 栈", "append、pop、索引访问；头部插入删除慢"),
    ("dict", "哈希表", "默认最常用；频次统计、去重、映射"),
    ("set", "哈希集合", "判重、集合运算"),
    ("collections.deque", "双端队列", "BFS、单调队列、0-1 BFS"),
    ("heapq", "最小堆", "Top K、流式中位数；最大堆通常存负数"),
    ("bisect", "二分工具", "bisect_left / bisect_right"),
    ("collections.Counter", "计数器", "字符频次、Top K 频率"),
    ("itertools.accumulate", "前缀和", "也可以自己手写前缀和数组"),
    ("functools.lru_cache", "记忆化搜索", "DFS + DP 很实用"),
]


CPP_LIBS = [
    ("vector", "动态数组", "面试必会；随机访问 O(1)"),
    ("string", "字符串", "substr / find / compare 常见"),
    ("deque", "双端队列", "头尾都快；窗口问题常用"),
    ("queue / stack", "队列 / 栈", "BFS、括号、递归改迭代"),
    ("priority_queue", "堆", "默认大根堆；小根堆写 greater<int>"),
    ("unordered_map / unordered_set", "哈希", "均摊 O(1)，大多数题首选"),
    ("map / set / multiset", "有序平衡树", "通常是红黑树实现，支持 O(log n) 有序操作"),
    ("sort / lower_bound / upper_bound", "算法库", "排序、二分、去重、区间边界"),
    ("nth_element", "快速选择", "第 k 小 / 第 k 大 很好用"),
    ("accumulate / gcd / lcm", "数值工具", "前缀、统计、数学题"),
]


SOURCES = [
    {
        "title": "LeetCode Top Interview 150",
        "url": "https://leetcode.com/studyplan/top-interview-150/",
        "used_for": "确认大厂面试高频题型覆盖范围与题目风格。",
    },
    {
        "title": "LeetCode 75",
        "url": "https://leetcode.com/studyplan/leetcode-75/",
        "used_for": "补充数组、图、堆、DP 等常见中频模式。",
    },
    {
        "title": "LeetCode Interview Crash Course: Data Structures and Algorithms",
        "url": "https://leetcode.com/studyplan/data-structure-and-algorithm/",
        "used_for": "对齐“面试导向”的算法主题清单。",
    },
    {
        "title": "OI Wiki",
        "url": "https://oi-wiki.org/",
        "used_for": "补全竞赛/面试都常见的数据结构与算法知识图谱。",
    },
    {
        "title": "cp-algorithms",
        "url": "https://cp-algorithms.com/",
        "used_for": "校对图论、数据结构、字符串算法、DP 进阶主题。",
    },
    {
        "title": "Python docs - heapq",
        "url": "https://docs.python.org/3/library/heapq.html",
        "used_for": "核对 Python 堆的语义与常用接口。",
    },
    {
        "title": "Python docs - collections",
        "url": "https://docs.python.org/3/library/collections.html",
        "used_for": "核对 deque / Counter 等常用容器。",
    },
    {
        "title": "cppreference - std::vector",
        "url": "https://en.cppreference.com/w/cpp/container/vector",
        "used_for": "核对 C++ vector 的定位和用法。",
    },
    {
        "title": "cppreference - std::map",
        "url": "https://en.cppreference.com/w/cpp/container/map",
        "used_for": "核对有序映射的复杂度，并注明常见实现为红黑树。",
    },
    {
        "title": "cppreference - std::priority_queue",
        "url": "https://en.cppreference.com/w/cpp/container/priority_queue",
        "used_for": "核对 C++ 堆接口与默认行为。",
    },
]


TOPICS: list[dict[str, object]] = []

TOPICS.extend(
    [
        {
            "slug": "sorting",
            "title": "排序、分治与快速选择",
            "priority": "P0",
            "tags": ["排序", "快排", "归并", "partition", "quickselect", "稳定性"],
            "summary": "所有题目的基础。你要会复杂度、稳定性、原地与非原地排序，以及 partition 思想。",
            "signals": [
                "题目直接要求排序、找第 k 大 / 第 k 小、统计逆序对。",
                "需要先排序再双指针、贪心或合并区间。",
                "面试官让你手写快排 / 归并排序。",
            ],
            "key_points": [
                "快速排序平均 O(n log n)，最坏 O(n^2)，不稳定，但原地。",
                "归并排序稳定、时间 O(n log n)，额外空间 O(n)。",
                "快速选择利用 partition，把找第 k 大做到平均 O(n)。",
                "知道 C++ 里 `sort` 很快，但基础排序仍要会手写。",
            ],
            "pitfalls": [
                "快排 pivot 选取不当会退化；重复元素多时要注意边界。",
                "归并时别忘了把剩余部分拼接上去。",
                "找第 k 大时注意和第 k 小之间的下标换算。",
            ],
            "python": code(
                """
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
                """
            ),
            "cpp": code(
                """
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
                """
            ),
            "examples": [
                {"id": "912", "title": "Sort an Array", "level": "M", "focus": "快排 / 归并 / 堆排模板"},
                {"id": "215", "title": "Kth Largest Element in an Array", "level": "M", "focus": "快速选择 / 堆"},
                {"id": "56", "title": "Merge Intervals", "level": "M", "focus": "排序后线性扫描"},
                {"id": "493", "title": "Reverse Pairs", "level": "H", "focus": "归并排序统计答案"},
            ],
        },
        {
            "slug": "binary-search",
            "title": "二分查找与答案二分",
            "priority": "P0",
            "tags": ["二分", "lower_bound", "upper_bound", "单调性", "答案二分"],
            "summary": "看到“有序”“最小满足条件”“最大可行值”就要想到二分。",
            "signals": [
                "数组有序，或某个判定函数随着答案变化单调。",
                "要求最左、最右位置，或者最小可行值 / 最大不可行值。",
                "题目规模很大，暴力枚举答案会超时。",
            ],
            "key_points": [
                "先想清楚区间定义：闭区间 [l, r] 还是左闭右开 [l, r)。",
                "模板最核心的是：`while l < r` 与判定函数。",
                "答案二分常配合贪心、前缀和、Dijkstra、滑动窗口判定。",
            ],
            "pitfalls": [
                "mid 更新时注意避免死循环。",
                "左边界和右边界模板别混。",
                "答案二分必须先证明单调性。",
            ],
            "python": code(
                """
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
                """
            ),
            "cpp": code(
                """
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
                """
            ),
            "examples": [
                {"id": "704", "title": "Binary Search", "level": "E", "focus": "标准模板"},
                {"id": "35", "title": "Search Insert Position", "level": "E", "focus": "lower_bound"},
                {"id": "33", "title": "Search in Rotated Sorted Array", "level": "M", "focus": "二分 + 分类讨论"},
                {"id": "875", "title": "Koko Eating Bananas", "level": "M", "focus": "答案二分"},
                {"id": "153", "title": "Find Minimum in Rotated Sorted Array", "level": "M", "focus": "边界判断"},
            ],
        },
        {
            "slug": "two-pointers-window",
            "title": "双指针与滑动窗口",
            "priority": "P0",
            "tags": ["双指针", "滑动窗口", "左右指针", "子串", "子数组"],
            "summary": "字符串和数组的超高频模式。一个题看到“连续区间”“最长最短”“去重”就该先想窗口。",
            "signals": [
                "题目涉及连续子数组、连续子串、最长 / 最短区间。",
                "数组有序后，用左右指针夹逼答案。",
                "窗口内只关心频次、和、种类数、是否满足约束。",
            ],
            "key_points": [
                "双指针常用于有序数组、链表、回文和区间夹逼。",
                "滑动窗口本质是“右扩 + 左缩”，让区间始终保持合法。",
                "最常见的状态是频次表、distinct 数、窗口和。",
            ],
            "pitfalls": [
                "窗口收缩条件写错最容易出 bug。",
                "需要分清“恰好满足”“至少满足”“至多满足”。",
                "很多窗口题需要先写出不变量，再决定什么时候更新答案。",
            ],
            "python": code(
                """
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
                """
            ),
            "cpp": code(
                """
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
                """
            ),
            "examples": [
                {"id": "167", "title": "Two Sum II - Input Array Is Sorted", "level": "M", "focus": "双指针夹逼"},
                {"id": "11", "title": "Container With Most Water", "level": "M", "focus": "贪心式双指针"},
                {"id": "42", "title": "Trapping Rain Water", "level": "H", "focus": "双指针 / 单调栈"},
                {"id": "3", "title": "Longest Substring Without Repeating Characters", "level": "M", "focus": "滑动窗口"},
                {"id": "76", "title": "Minimum Window Substring", "level": "H", "focus": "窗口收缩逻辑"},
            ],
        },
    ]
)

TOPICS.extend(
    [
        {
            "slug": "prefix-sum",
            "title": "前缀和、差分与扫描线",
            "priority": "P0",
            "tags": ["前缀和", "差分", "扫描线", "区间和", "哈希前缀"],
            "summary": "凡是“多次区间求和”“统计满足某条件的子数组”“很多区间加减”都先想前缀和 / 差分。",
            "signals": [
                "重复询问某个子数组 / 子矩阵的和。",
                "统计和为 k 的子数组个数、最长长度。",
                "很多区间加一减一，最终只关心每个点的累积值。",
            ],
            "key_points": [
                "前缀和把区间和化成两次查询之差。",
                "哈希 + 前缀和可统计某些和出现了多少次。",
                "差分数组适合离线区间修改，最后一遍前缀恢复。",
            ],
            "pitfalls": [
                "前缀和数组通常多开一位，避免边界特判。",
                "哈希统计时先查再加还是先加再查，顺序别写反。",
                "二维前缀和和差分的下标偏移很容易出错。",
            ],
            "python": code(
                """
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
                """
            ),
            "cpp": code(
                """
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
                """
            ),
            "examples": [
                {"id": "560", "title": "Subarray Sum Equals K", "level": "M", "focus": "哈希 + 前缀和"},
                {"id": "523", "title": "Continuous Subarray Sum", "level": "M", "focus": "模运算 + 前缀和"},
                {"id": "1094", "title": "Car Pooling", "level": "M", "focus": "差分数组"},
                {"id": "304", "title": "Range Sum Query 2D - Immutable", "level": "M", "focus": "二维前缀和"},
            ],
        },
        {
            "slug": "hash-table",
            "title": "哈希表与频次统计",
            "priority": "P0",
            "tags": ["哈希", "dict", "unordered_map", "计数", "分组"],
            "summary": "几乎是面试最常用的数据结构。查找、频次统计、映射、去重、分组都靠它。",
            "signals": [
                "题目出现“是否出现过”“频次”“分组”“映射”“O(1) 查询”。",
                "需要把值映射到下标、频次、列表。",
                "想要把暴力 O(n^2) 降到 O(n)。",
            ],
            "key_points": [
                "判断元素是否存在，用 set；统计次数，用 dict / Counter。",
                "哈希表是无序的；需要有序就换 map / set。",
                "字符串分组常用排序后的字符串或频次数组做 key。",
            ],
            "pitfalls": [
                "Python 里可变对象不能直接作为 key。",
                "C++ 自定义哈希要注意 pair / tuple 场景。",
                "unordered_map 最坏复杂度会退化，但面试中通常可接受。",
            ],
            "python": code(
                """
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
                """
            ),
            "cpp": code(
                """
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
                """
            ),
            "examples": [
                {"id": "1", "title": "Two Sum", "level": "E", "focus": "值到下标的映射"},
                {"id": "49", "title": "Group Anagrams", "level": "M", "focus": "分组哈希"},
                {"id": "128", "title": "Longest Consecutive Sequence", "level": "M", "focus": "set 判重 + 起点枚举"},
                {"id": "347", "title": "Top K Frequent Elements", "level": "M", "focus": "哈希 + 堆 / 桶"},
            ],
        },
        {
            "slug": "stack-queue",
            "title": "栈、队列、单调栈与单调队列",
            "priority": "P0",
            "tags": ["栈", "队列", "单调栈", "单调队列", "next greater"],
            "summary": "一类非常高频的“结构化思维”题。会用它的人几分钟写完，不会的人容易卡死。",
            "signals": [
                "括号匹配、表达式求值、撤销回退。",
                "求下一个更大 / 更小元素、柱状图面积、温度等待天数。",
                "滑动窗口最大值 / 最小值，要求 O(n)。",
            ],
            "key_points": [
                "栈适合维护“最近、尚未匹配”的元素。",
                "单调栈本质是维护一组候选，元素只进栈出栈一次。",
                "单调队列用于滑动窗口极值，队头永远是当前答案。",
            ],
            "pitfalls": [
                "单调栈要想清楚存下标还是存值，通常存下标更通用。",
                "滑动窗口队列里要先弹出过期元素，再加入新元素。",
                "注意是严格单调还是非严格单调。",
            ],
            "python": code(
                """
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
                """
            ),
            "cpp": code(
                """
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
                """
            ),
            "examples": [
                {"id": "20", "title": "Valid Parentheses", "level": "E", "focus": "基础栈"},
                {"id": "155", "title": "Min Stack", "level": "M", "focus": "辅助栈设计"},
                {"id": "739", "title": "Daily Temperatures", "level": "M", "focus": "单调栈"},
                {"id": "84", "title": "Largest Rectangle in Histogram", "level": "H", "focus": "边界 + 单调栈"},
                {"id": "239", "title": "Sliding Window Maximum", "level": "H", "focus": "单调队列"},
            ],
        },
        {
            "slug": "heap",
            "title": "堆、Top K 与双堆",
            "priority": "P0",
            "tags": ["堆", "priority_queue", "heapq", "Top K", "双堆"],
            "summary": "只要题目提到实时维护最大值 / 最小值 / 第 k 大，优先想堆。",
            "signals": [
                "数据流、实时插入、不断查询最大 / 最小 / 中位数。",
                "找前 k 大、前 k 小、合并 k 个有序结构。",
                "候选集很大，但每次只关心最优几个元素。",
            ],
            "key_points": [
                "Python `heapq` 是最小堆；最大堆通常存负数。",
                "C++ `priority_queue<int>` 默认大根堆；小根堆用 `greater<int>`。",
                "流式中位数常用双堆：左边大根堆，右边小根堆。",
            ],
            "pitfalls": [
                "堆不保证整体有序，只保证堆顶最值。",
                "懒删除技巧很常见，但需要额外哈希记录无效元素。",
                "Top K 题别忘了比较小根堆大小是否超过 k。",
            ],
            "python": code(
                """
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
                """
            ),
            "cpp": code(
                """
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
                """
            ),
            "examples": [
                {"id": "215", "title": "Kth Largest Element in an Array", "level": "M", "focus": "堆 / 快速选择"},
                {"id": "347", "title": "Top K Frequent Elements", "level": "M", "focus": "小根堆保留前 k"},
                {"id": "295", "title": "Find Median from Data Stream", "level": "H", "focus": "双堆"},
                {"id": "23", "title": "Merge k Sorted Lists", "level": "H", "focus": "多路归并"},
            ],
        },
    ]
)

TOPICS.extend(
    [
        {
            "slug": "linked-list",
            "title": "链表基础与经典操作",
            "priority": "P0",
            "tags": ["链表", "快慢指针", "dummy node", "翻转", "合并"],
            "summary": "链表题本身不难，但非常考代码细节、指针顺序和 dummy node 的使用习惯。",
            "signals": [
                "反转、合并、重排、删除倒数第 k 个节点。",
                "判断是否有环、找环入口、中点、相交点。",
                "需要原地操作节点，不允许额外数组。",
            ],
            "key_points": [
                "几乎所有链表题都建议先画图。",
                "dummy node 能统一头节点被修改的情况。",
                "快慢指针能解决中点、环、k 步差等问题。",
            ],
            "pitfalls": [
                "改指针顺序错一步就会断链。",
                "反转链表要先保存 `next`。",
                "链表排序 / 重排时要注意断开中间节点。",
            ],
            "python": code(
                """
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
                """
            ),
            "cpp": code(
                """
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
                """
            ),
            "examples": [
                {"id": "206", "title": "Reverse Linked List", "level": "E", "focus": "翻转模板"},
                {"id": "141", "title": "Linked List Cycle", "level": "E", "focus": "快慢指针"},
                {"id": "21", "title": "Merge Two Sorted Lists", "level": "E", "focus": "dummy node"},
                {"id": "143", "title": "Reorder List", "level": "M", "focus": "中点 + 翻转 + 合并"},
            ],
        },
        {
            "slug": "tree-traversal",
            "title": "二叉树遍历、递归与层序遍历",
            "priority": "P0",
            "tags": ["树", "DFS", "BFS", "递归", "层序遍历", "前中后序"],
            "summary": "二叉树题极高频。你要做到看到题就能快速判断是 DFS、BFS 还是树形 DP。",
            "signals": [
                "题目要求最大深度、路径和、最近公共祖先、层序输出。",
                "节点之间天然有父子关系。",
                "解法要在子树信息基础上合并答案。",
            ],
            "key_points": [
                "递归函数要先定义返回值含义。",
                "层序遍历通常用队列，DFS 通常用递归或显式栈。",
                "树题写法最稳的是：base case -> 递归左右 -> 合并结果。",
            ],
            "pitfalls": [
                "别把二叉树和 BST 混为一谈。",
                "路径题要分清是“从根开始”还是“任意起点任意终点”。",
                "递归时返回值和全局答案各自负责什么要想清楚。",
            ],
            "python": code(
                """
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
                """
            ),
            "cpp": code(
                """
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
                """
            ),
            "examples": [
                {"id": "102", "title": "Binary Tree Level Order Traversal", "level": "M", "focus": "层序模板"},
                {"id": "104", "title": "Maximum Depth of Binary Tree", "level": "E", "focus": "DFS 基础"},
                {"id": "226", "title": "Invert Binary Tree", "level": "E", "focus": "递归交换"},
                {"id": "236", "title": "Lowest Common Ancestor of a Binary Tree", "level": "M", "focus": "树上递归定义"},
                {"id": "124", "title": "Binary Tree Maximum Path Sum", "level": "H", "focus": "树形 DP"},
            ],
        },
        {
            "slug": "bst-red-black",
            "title": "BST、平衡树与红黑树",
            "priority": "P1",
            "tags": ["BST", "AVL", "红黑树", "set", "map", "有序容器"],
            "summary": "BST 与平衡树是“有序数据结构”的核心。红黑树在面试中更常被问概念，而不是完整手写实现。",
            "signals": [
                "需要有序插入、删除、查询第 k 小、前驱后继。",
                "需要在 O(log n) 内维护一个动态有序集合。",
                "被追问 `map/set` 与 `unordered_map/set` 的差异。",
            ],
            "key_points": [
                "普通 BST 最坏会退化成链表，平衡树保证 O(log n)。",
                "红黑树核心是颜色约束 + 旋转 + 染色，工程上比 AVL 更常见。",
                "常见实现里 `std::map / std::set` 往往是红黑树，但这是实现细节，不是标准硬性要求。",
                "面试里更常考：BST 性质、验证、增删查、迭代器、中序有序。",
            ],
            "pitfalls": [
                "BST 题要注意严格小于和小于等于的区别。",
                "红黑树从零手写代价大，优先掌握性质和旋转思想。",
                "别把堆和 BST 搞混：堆只保证局部序，BST 保证中序有序。",
            ],
            "python": code(
                """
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
                """
            ),
            "cpp": code(
                """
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
                """
            ),
            "examples": [
                {"id": "98", "title": "Validate Binary Search Tree", "level": "M", "focus": "BST 定义"},
                {"id": "230", "title": "Kth Smallest Element in a BST", "level": "M", "focus": "中序遍历"},
                {"id": "235", "title": "Lowest Common Ancestor of a Binary Search Tree", "level": "M", "focus": "利用有序性"},
                {"id": "1206", "title": "Design Skiplist", "level": "H", "focus": "跳表作为平衡树替代设计题"},
            ],
        },
        {
            "slug": "trie",
            "title": "Trie、字典树与 XOR Trie",
            "priority": "P1",
            "tags": ["Trie", "字典树", "前缀树", "XOR", "字符串索引"],
            "summary": "字符串前缀检索和位运算异或最大值的常见武器。",
            "signals": [
                "题目涉及单词前缀、词典匹配、自动补全。",
                "需要高效判断某前缀是否存在。",
                "求与某数异或结果最大，通常想到 bitwise trie。",
            ],
            "key_points": [
                "每个节点代表一个前缀，边代表字符 / 二进制位。",
                "字符串 Trie 常用于搜索和前缀统计。",
                "异或 Trie 通常从高位到低位贪心走相反位。",
            ],
            "pitfalls": [
                "Trie 容易写得很占空间，工程里常要压缩。",
                "字符串匹配题经常要在 Trie 基础上配合 DFS / 回溯。",
                "注意大小写、字符集和结束标记。",
            ],
            "python": code(
                """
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
                """
            ),
            "cpp": code(
                """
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
                """
            ),
            "examples": [
                {"id": "208", "title": "Implement Trie (Prefix Tree)", "level": "M", "focus": "Trie 基础模板"},
                {"id": "211", "title": "Design Add and Search Words Data Structure", "level": "M", "focus": "Trie + DFS"},
                {"id": "212", "title": "Word Search II", "level": "H", "focus": "Trie + 回溯剪枝"},
                {"id": "421", "title": "Maximum XOR of Two Numbers in an Array", "level": "M", "focus": "XOR Trie"},
            ],
        },
        {
            "slug": "backtracking",
            "title": "回溯、DFS 与分治搜索",
            "priority": "P0",
            "tags": ["回溯", "DFS", "子集", "排列", "组合", "剪枝"],
            "summary": "回溯题的本质是“枚举一棵决策树”，关键在于状态设计、撤销操作和剪枝。",
            "signals": [
                "所有子集、排列、组合、路径枚举。",
                "N 皇后、括号生成、切割、分配等搜索问题。",
                "题目规模不大，但需要遍历所有可能方案。",
            ],
            "key_points": [
                "回溯模板：选择 -> 递归 -> 撤销选择。",
                "排列题常用 `used` 数组；组合题常用 `start` 控制起点。",
                "排序后剪枝能明显降低分支数。",
            ],
            "pitfalls": [
                "别忘了撤销现场。",
                "去重题通常需要先排序，然后跳过同层重复。",
                "面试时要先说清楚状态、终止条件和剪枝策略。",
            ],
            "python": code(
                """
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
                """
            ),
            "cpp": code(
                """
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
                """
            ),
            "examples": [
                {"id": "46", "title": "Permutations", "level": "M", "focus": "排列回溯"},
                {"id": "78", "title": "Subsets", "level": "M", "focus": "子集回溯"},
                {"id": "39", "title": "Combination Sum", "level": "M", "focus": "组合 + 剪枝"},
                {"id": "51", "title": "N-Queens", "level": "H", "focus": "约束搜索"},
                {"id": "79", "title": "Word Search", "level": "M", "focus": "二维 DFS"},
            ],
        },
        {
            "slug": "greedy-interval",
            "title": "贪心与区间问题",
            "priority": "P1",
            "tags": ["贪心", "区间", "排序", "局部最优", "覆盖"],
            "summary": "很多题不是 DP，而是“证明局部最优能导向全局最优”。",
            "signals": [
                "要求最少区间数、最多不重叠数、能否到达终点。",
                "每步只需选当前最优选择。",
                "题目常与排序后的区间处理结合出现。",
            ],
            "key_points": [
                "贪心最关键的是证明，不是写代码。",
                "区间题常见套路：按起点排序合并、按终点排序选最多。",
                "如果贪心写不出来，再想 DP 或图论。",
            ],
            "pitfalls": [
                "很多题看起来像贪心，实则需要 DP。",
                "跳跃游戏、加油站要解释为什么局部策略成立。",
                "区间端点是否闭合要一致。",
            ],
            "python": code(
                """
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
                """
            ),
            "cpp": code(
                """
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
                """
            ),
            "examples": [
                {"id": "55", "title": "Jump Game", "level": "M", "focus": "最远可达贪心"},
                {"id": "45", "title": "Jump Game II", "level": "M", "focus": "分层贪心"},
                {"id": "435", "title": "Non-overlapping Intervals", "level": "M", "focus": "按终点排序"},
                {"id": "763", "title": "Partition Labels", "level": "M", "focus": "边界贪心"},
                {"id": "134", "title": "Gas Station", "level": "M", "focus": "可行起点推导"},
            ],
        },
    ]
)

TOPICS.extend(
    [
        {
            "slug": "graph-traversal",
            "title": "图遍历：DFS、BFS 与网格图",
            "priority": "P0",
            "tags": ["图", "DFS", "BFS", "邻接表", "网格图", "连通块"],
            "summary": "图题第一步永远是建模：点是什么、边是什么、有向还是无向、权重有没有。",
            "signals": [
                "岛屿、连通块、社交关系、依赖关系、最短步数。",
                "网格题可把每个格子视为节点。",
                "要求最少步数，多半先想 BFS。",
            ],
            "key_points": [
                "无权最短路优先 BFS；只是遍历连通块则 DFS/BFS 都行。",
                "图的存储以邻接表最常见。",
                "网格 BFS / DFS 重点在方向数组和 visited。",
            ],
            "pitfalls": [
                "无向图建边要双向。",
                "BFS 访问标记最好在入队时做，避免重复入队。",
                "递归 DFS 在 Python 里可能爆栈，必要时改显式栈。",
            ],
            "python": code(
                """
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
                """
            ),
            "cpp": code(
                """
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
                """
            ),
            "examples": [
                {"id": "200", "title": "Number of Islands", "level": "M", "focus": "网格 DFS / BFS"},
                {"id": "133", "title": "Clone Graph", "level": "M", "focus": "图遍历 + 拷贝"},
                {"id": "994", "title": "Rotting Oranges", "level": "M", "focus": "多源 BFS"},
                {"id": "127", "title": "Word Ladder", "level": "H", "focus": "图建模 + BFS"},
            ],
        },
        {
            "slug": "topo",
            "title": "拓扑排序与 DAG",
            "priority": "P1",
            "tags": ["拓扑排序", "DAG", "入度", "课程表", "有向图"],
            "summary": "依赖关系题几乎都能抽象成 DAG。无环时才能有拓扑序。",
            "signals": [
                "先修课、依赖、编译顺序、任务调度。",
                "题目要判断图中是否有环。",
                "边有方向，且语义是“必须先做 A 才能做 B”。",
            ],
            "key_points": [
                "Kahn 算法：统计入度，把入度为 0 的点入队。",
                "DFS 拓扑排序本质上是后序逆序。",
                "DAG 上很多题可以转成 DP。",
            ],
            "pitfalls": [
                "有向图和无向图的建图方式不同。",
                "课程表 II 要输出顺序；课程表 I 只要判断可行。",
                "矩阵中的严格递增路径也可视作 DAG。",
            ],
            "python": code(
                """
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
                """
            ),
            "cpp": code(
                """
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
                """
            ),
            "examples": [
                {"id": "207", "title": "Course Schedule", "level": "M", "focus": "判环"},
                {"id": "210", "title": "Course Schedule II", "level": "M", "focus": "输出拓扑序"},
                {"id": "269", "title": "Alien Dictionary", "level": "H", "focus": "建图 + 字典序"},
                {"id": "329", "title": "Longest Increasing Path in a Matrix", "level": "H", "focus": "DAG 思维"},
            ],
        },
        {
            "slug": "union-find",
            "title": "并查集、连通块与最小生成树",
            "priority": "P1",
            "tags": ["并查集", "DSU", "Union Find", "MST", "Kruskal"],
            "summary": "并查集非常适合处理动态连通性；Kruskal 算法几乎离不开它。",
            "signals": [
                "连通块合并、朋友圈、冗余边、岛屿动态合并。",
                "最小生成树、边按权值排序后逐步选择。",
                "需要快速回答两个点是否属于同一集合。",
            ],
            "key_points": [
                "核心优化是路径压缩 + 按秩 / 按大小合并。",
                "Kruskal：边排序，从小到大尝试加入，不成环就选。",
                "并查集本身不适合回答复杂路径信息，但判断联通很强。",
            ],
            "pitfalls": [
                "find 写成递归时别忘了路径压缩。",
                "编号从 0 还是从 1 要统一。",
                "MST 的图通常是无向图。",
            ],
            "python": code(
                """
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
                """
            ),
            "cpp": code(
                """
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
                """
            ),
            "examples": [
                {"id": "547", "title": "Number of Provinces", "level": "M", "focus": "并查集 / DFS 都可"},
                {"id": "684", "title": "Redundant Connection", "level": "M", "focus": "成环检测"},
                {"id": "721", "title": "Accounts Merge", "level": "M", "focus": "合并集合"},
                {"id": "1584", "title": "Min Cost to Connect All Points", "level": "M", "focus": "Kruskal / Prim"},
            ],
        },
        {
            "slug": "shortest-path",
            "title": "最短路：Dijkstra、0-1 BFS、Bellman-Ford、Floyd",
            "priority": "P1",
            "tags": ["最短路", "Dijkstra", "Bellman-Ford", "Floyd", "0-1 BFS"],
            "summary": "图上最短路是经典高频追问点，尤其是 Dijkstra 和无权 BFS 的区别必须清楚。",
            "signals": [
                "边有权值，需要从起点到终点最小代价。",
                "无权图求最少步数，优先 BFS。",
                "边权只有 0/1，可考虑 0-1 BFS。",
            ],
            "key_points": [
                "Dijkstra 适合非负边权。",
                "Bellman-Ford 能处理负权边，还能检测负环，但更慢。",
                "Floyd 适合点少、需要全源最短路。",
                "0-1 BFS 用 deque，把 0 权边放队首，1 权边放队尾。",
            ],
            "pitfalls": [
                "Dijkstra 不能直接处理负权边。",
                "堆优化 Dijkstra 弹出的状态可能是旧状态，要跳过。",
                "图存成邻接表更自然：`g[u] = [(v, w), ...]`。",
            ],
            "python": code(
                """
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
                """
            ),
            "cpp": code(
                """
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
                """
            ),
            "examples": [
                {"id": "743", "title": "Network Delay Time", "level": "M", "focus": "Dijkstra 基础"},
                {"id": "787", "title": "Cheapest Flights Within K Stops", "level": "M", "focus": "Bellman-Ford / 分层最短路"},
                {"id": "1091", "title": "Shortest Path in Binary Matrix", "level": "M", "focus": "无权 BFS"},
                {"id": "1631", "title": "Path With Minimum Effort", "level": "M", "focus": "最短路 / 并查集 / 二分"},
            ],
        },
        {
            "slug": "tree-advanced",
            "title": "树上算法：LCA、直径、二叉提升与树形 DP",
            "priority": "P2",
            "tags": ["LCA", "树直径", "binary lifting", "树形DP", "reroot"],
            "summary": "如果面试官开始追问树的更深层技巧，这一块就是加分区。",
            "signals": [
                "多次询问两个节点的公共祖先。",
                "树上最长路径、子树信息、换根统计。",
                "节点间路径相关的高级问题。",
            ],
            "key_points": [
                "LCA 可用二叉提升，预处理 O(n log n)，查询 O(log n)。",
                "树直径可以两次 DFS / BFS，也可以树形 DP。",
                "树形 DP 核心是定义每个节点向父亲返回什么。",
            ],
            "pitfalls": [
                "树也是图，建边通常是双向的，但 DFS 要传父节点避免回头。",
                "LCA 预处理深度和祖先表时边界很多。",
                "树形 DP 要区分局部返回值和全局答案。",
            ],
            "python": code(
                """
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
                """
            ),
            "cpp": code(
                """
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
                """
            ),
            "examples": [
                {"id": "543", "title": "Diameter of Binary Tree", "level": "E", "focus": "树直径 / 树形 DP"},
                {"id": "1483", "title": "Kth Ancestor of a Tree Node", "level": "H", "focus": "二叉提升"},
                {"id": "337", "title": "House Robber III", "level": "M", "focus": "树形 DP"},
                {"id": "1245", "title": "Tree Diameter", "level": "M", "focus": "两次 BFS / DFS"},
            ],
        },
    ]
)

TOPICS.extend(
    [
        {
            "slug": "dp-basic",
            "title": "动态规划入门：线性 DP 与网格 DP",
            "priority": "P0",
            "tags": ["DP", "动态规划", "线性DP", "网格DP", "状态转移"],
            "summary": "DP 是面试必考大项。最重要的是能把问题拆成状态、转移和初始化。",
            "signals": [
                "最优值、方案数、可行性，且存在重叠子问题。",
                "当前答案依赖前面若干状态。",
                "暴力搜索能写，但会重复计算。",
            ],
            "key_points": [
                "先定义 `dp[i]` / `dp[i][j]` 的含义，再写转移。",
                "初始条件、遍历顺序、状态压缩都很关键。",
                "记忆化搜索和自底向上 DP 本质一致。",
            ],
            "pitfalls": [
                "状态定义模糊，转移就会全错。",
                "遍历顺序必须和依赖关系一致。",
                "很多题可以压缩空间，但先写对比写省更重要。",
            ],
            "python": code(
                """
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
                """
            ),
            "cpp": code(
                """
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
                """
            ),
            "examples": [
                {"id": "70", "title": "Climbing Stairs", "level": "E", "focus": "最基础线性 DP"},
                {"id": "198", "title": "House Robber", "level": "M", "focus": "打家劫舍模板"},
                {"id": "62", "title": "Unique Paths", "level": "M", "focus": "网格 DP"},
                {"id": "746", "title": "Min Cost Climbing Stairs", "level": "E", "focus": "状态压缩"},
            ],
        },
        {
            "slug": "dp-advanced",
            "title": "背包、LIS、字符串 DP、区间 DP 与数位 DP",
            "priority": "P1",
            "tags": ["背包", "LIS", "LCS", "区间DP", "digit DP", "状态压缩"],
            "summary": "这部分是中高级 DP 的核心集合，常常决定你能不能过 harder 的面试题。",
            "signals": [
                "选或不选、容量限制、方案数统计，优先想背包。",
                "最长递增子序列、编辑距离、最长公共子序列是序列 / 字符串 DP。",
                "括号、回文、戳气球等常见区间 DP。",
                "按位枚举数字并带限制，通常是数位 DP。",
            ],
            "key_points": [
                "0/1 背包倒序遍历，完全背包正序遍历。",
                "LIS 可用 O(n log n) 贪心 + 二分优化。",
                "LCS / 编辑距离是双串 DP 的基础模板。",
                "区间 DP 常按区间长度递增枚举。",
                "数位 DP 关键是 `pos / tight / started / mask` 这类状态。",
            ],
            "pitfalls": [
                "背包题最容易把正序和倒序写反。",
                "LIS 的二分优化模板要会解释 `tails` 数组含义。",
                "区间 DP 的循环顺序错误会直接导致未定义状态。",
            ],
            "python": code(
                """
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
                """
            ),
            "cpp": code(
                """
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
                """
            ),
            "examples": [
                {"id": "322", "title": "Coin Change", "level": "M", "focus": "完全背包 / 最短路思维"},
                {"id": "416", "title": "Partition Equal Subset Sum", "level": "M", "focus": "0/1 背包"},
                {"id": "300", "title": "Longest Increasing Subsequence", "level": "M", "focus": "LIS"},
                {"id": "1143", "title": "Longest Common Subsequence", "level": "M", "focus": "字符串 DP"},
                {"id": "72", "title": "Edit Distance", "level": "H", "focus": "经典编辑距离"},
                {"id": "312", "title": "Burst Balloons", "level": "H", "focus": "区间 DP"},
                {"id": "233", "title": "Number of Digit One", "level": "H", "focus": "数位 DP"},
            ],
        },
        {
            "slug": "fenwick-segtree",
            "title": "Fenwick 树、线段树与懒标记",
            "priority": "P2",
            "tags": ["树状数组", "Fenwick", "线段树", "Segment Tree", "Lazy Propagation"],
            "summary": "面试里不一定必问，但一旦问到就是非常强的区分项。",
            "signals": [
                "频繁单点修改 + 前缀 / 区间查询。",
                "区间修改 + 区间查询。",
                "需要比前缀和更动态的数据结构。",
            ],
            "key_points": [
                "Fenwick 树适合前缀和、单点更新，代码短、好写。",
                "线段树更通用，可维护区间最值、区间和、懒标记。",
                "很多面试里只要求你说思路或写 Fenwick 树。",
            ],
            "pitfalls": [
                "树状数组通常使用 1-based index。",
                "线段树区间边界和 mid 分裂最容易出错。",
                "懒标记别忘了 pushdown / pushup。",
            ],
            "python": code(
                """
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
                """
            ),
            "cpp": code(
                """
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
                """
            ),
            "examples": [
                {"id": "307", "title": "Range Sum Query - Mutable", "level": "M", "focus": "树状数组 / 线段树"},
                {"id": "315", "title": "Count of Smaller Numbers After Self", "level": "H", "focus": "离散化 + 树状数组"},
                {"id": "327", "title": "Count of Range Sum", "level": "H", "focus": "前缀和 + 树状结构"},
                {"id": "729", "title": "My Calendar I", "level": "M", "focus": "有序集合 / 线段树思维"},
            ],
        },
        {
            "slug": "string-algorithms",
            "title": "字符串算法：KMP、Z、滚动哈希与 Manacher",
            "priority": "P2",
            "tags": ["KMP", "Z algorithm", "rolling hash", "Manacher", "字符串匹配"],
            "summary": "不是每轮都考，但如果你会，很多字符串 hard 题会立刻降维。",
            "signals": [
                "模式串匹配、重复子串、最长回文、最长重复子串。",
                "暴力比较所有子串明显太慢。",
                "题目围绕前后缀、border、重复结构展开。",
            ],
            "key_points": [
                "KMP 核心是 `next / lps` 数组，避免匹配失败后回退主串。",
                "Z 算法也很适合处理前缀匹配。",
                "滚动哈希适合子串去重、二分答案。",
                "Manacher 是线性时间最长回文子串算法，面试知道思路即可。",
            ],
            "pitfalls": [
                "KMP 最容易错的是 `lps` 的构造。",
                "滚动哈希要小心冲突，可双哈希降低风险。",
                "面试如果时间不够，先给出更易写的 O(n^2) 再优化也可以。",
            ],
            "python": code(
                """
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
                """
            ),
            "cpp": code(
                """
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
                """
            ),
            "examples": [
                {"id": "28", "title": "Find the Index of the First Occurrence in a String", "level": "E", "focus": "KMP 入门"},
                {"id": "459", "title": "Repeated Substring Pattern", "level": "E", "focus": "前后缀性质"},
                {"id": "214", "title": "Shortest Palindrome", "level": "H", "focus": "KMP / 哈希"},
                {"id": "1044", "title": "Longest Duplicate Substring", "level": "H", "focus": "二分 + 哈希"},
                {"id": "5", "title": "Longest Palindromic Substring", "level": "M", "focus": "中心扩展 / Manacher"},
            ],
        },
        {
            "slug": "bit-math",
            "title": "位运算、组合枚举与数学基础",
            "priority": "P1",
            "tags": ["bitmask", "位运算", "快速幂", "gcd", "质数", "组合数"],
            "summary": "位运算和基础数论是高性价比知识点，很多题会突然因为它而大幅简化。",
            "signals": [
                "状态可以用是否选择来表示。",
                "要求高效处理奇偶、bit 个数、异或、子集枚举。",
                "题目有大指数、取模、质数、最大公约数。",
            ],
            "key_points": [
                "lowbit: `x & -x`；枚举子集：`sub = (sub - 1) & mask`。",
                "快速幂是模运算必备。",
                "gcd / lcm / 筛法是常用数学工具。",
                "很多回溯题也能转成 bitmask DP。",
            ],
            "pitfalls": [
                "注意位运算优先级，括号别省。",
                "取模乘法要注意溢出。",
                "C++ 左移位数别超过类型宽度。",
            ],
            "python": code(
                """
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
                """
            ),
            "cpp": code(
                """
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
                """
            ),
            "examples": [
                {"id": "136", "title": "Single Number", "level": "E", "focus": "异或"},
                {"id": "191", "title": "Number of 1 Bits", "level": "E", "focus": "bit 技巧"},
                {"id": "338", "title": "Counting Bits", "level": "E", "focus": "位 DP"},
                {"id": "50", "title": "Pow(x, n)", "level": "M", "focus": "快速幂"},
                {"id": "204", "title": "Count Primes", "level": "M", "focus": "埃氏筛"},
            ],
        },
        {
            "slug": "design-ds",
            "title": "设计题数据结构：LRU、LFU、Min Stack、RandomizedSet",
            "priority": "P1",
            "tags": ["设计题", "LRU", "LFU", "RandomizedSet", "O(1)"],
            "summary": "大厂非常爱问“设计一个支持若干操作且复杂度满足要求的数据结构”。",
            "signals": [
                "题目明确要求多种操作都是 O(1) 或 O(log n)。",
                "需要维护最近最少使用、出现频次、随机访问。",
                "需要把多个基础结构组合起来。",
            ],
            "key_points": [
                "LRU = 哈希表 + 双向链表。",
                "RandomizedSet = 数组 + 哈希表记录下标。",
                "LFU 比 LRU 更复杂，常用 `freq -> 双向链表` 分层维护。",
            ],
            "pitfalls": [
                "设计题最容易漏边界：容量为 0、重复插入、删除尾节点。",
                "别只会背代码，要会解释为什么复杂度成立。",
                "双向链表搭配 dummy head/tail 会稳很多。",
            ],
            "python": code(
                """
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
                """
            ),
            "cpp": code(
                """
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
                """
            ),
            "examples": [
                {"id": "146", "title": "LRU Cache", "level": "M", "focus": "哈希 + 双向链表"},
                {"id": "380", "title": "Insert Delete GetRandom O(1)", "level": "M", "focus": "数组 + 哈希"},
                {"id": "460", "title": "LFU Cache", "level": "H", "focus": "多层链表 / 哈希"},
                {"id": "155", "title": "Min Stack", "level": "M", "focus": "辅助结构设计"},
            ],
        },
    ]
)


LOW_FREQUENCY = [
    "强连通分量（Kosaraju / Tarjan）：少数图论面试会追问。",
    "桥与割点：偏图论进阶，面试偶尔加分。",
    "最大流 / 最小割：通用软件岗相对低频，但图算法岗可能考。",
    "Treap / 跳表 / B 树：系统、数据库、存储相关岗位更值得补。",
    "计算几何：通用互联网面试低频，可放最后。",
]


OJ_QUICK_TIPS = [
    "先写 `import sys` 和 `input = sys.stdin.readline`，大多数 OJ 都够用。",
    "读到文件末尾时，用 `for line in sys.stdin:`。",
    "题目给了 `t` 组数据，就先读 `t = int(input())`，然后循环 `t` 次。",
    "字符串里可能有空格，这时不要 `split()`，而要 `input().rstrip(\"\\n\")`。",
    "输出数组时最常见写法是 `print(*ans)`。",
    "倒置字符串直接用 `s[::-1]`。",
    "格式化小数常用 `f\"{x:.3f}\"`，补前导零常用 `f\"{n:09d}\"`。",
    "SPJ 题通常更看结果是否满足条件，不一定要求唯一答案。",
]


OJ_TEMPLATES = [
    {
        "no": 1,
        "title": "只有输出",
        "pattern": "固定输出",
        "summary": "不读输入，直接输出指定字符串。",
        "tip": "题面可能把字符一行一行拆开展示，但本质仍然是输出完整结果。",
        "code": code(
            """
            print("Hello Nowcoder!")
            """
        ),
    },
    {
        "no": 2,
        "title": "单组 A+B",
        "pattern": "单组整数输入",
        "summary": "最基础的两个整数读入与输出。",
        "tip": "记住 `map(int, input().split())` 这一行。",
        "code": code(
            """
            import sys
            input = sys.stdin.readline

            a, b = map(int, input().split())
            print(a + b)
            """
        ),
    },
    {
        "no": 3,
        "title": "多组 A+B，EOF 形式",
        "pattern": "读到文件末尾",
        "summary": "OJ 输入最常见模板之一。",
        "tip": "你刚才写的就是这个模板，完全正确。",
        "code": code(
            """
            import sys

            for line in sys.stdin:
                a, b = map(int, line.split())
                print(a + b)
            """
        ),
    },
    {
        "no": 4,
        "title": "多组 A+B，T 组形式",
        "pattern": "先给组数",
        "summary": "先读一行 `t`，然后循环处理每组输入。",
        "tip": "大多数笔试题都是这种模式。",
        "code": code(
            """
            import sys
            input = sys.stdin.readline

            t = int(input())
            for _ in range(t):
                a, b = map(int, input().split())
                print(a + b)
            """
        ),
    },
    {
        "no": 5,
        "title": "多组 A+B，0 0 结束",
        "pattern": "哨兵结束",
        "summary": "不是 EOF，而是用特殊输入表示结束。",
        "tip": "记得先判断结束条件，再输出。",
        "code": code(
            """
            import sys
            input = sys.stdin.readline

            while True:
                a, b = map(int, input().split())
                if a == 0 and b == 0:
                    break
                print(a + b)
            """
        ),
    },
    {
        "no": 6,
        "title": "单组一维数组求和",
        "pattern": "长度 + 一维数组",
        "summary": "先读 `n`，再读第二行数组。",
        "tip": "大多数 OJ 会保证第二行元素个数就是 `n`。",
        "code": code(
            """
            import sys
            input = sys.stdin.readline

            n = int(input())
            arr = list(map(int, input().split()))
            print(sum(arr))
            """
        ),
    },
    {
        "no": 7,
        "title": "多组一维数组，T 组形式",
        "pattern": "T 组 + 数组",
        "summary": "每组先给数组长度，再给数组内容。",
        "tip": "注意总数据量约束通常会写成 `sum n <= ...`。",
        "code": code(
            """
            import sys
            input = sys.stdin.readline

            t = int(input())
            for _ in range(t):
                n = int(input())
                arr = list(map(int, input().split()))
                print(sum(arr))
            """
        ),
    },
    {
        "no": 8,
        "title": "单组二维数组求和",
        "pattern": "n 行 m 列",
        "summary": "二维数组题不一定真的要存下来，边读边累加更省空间。",
        "tip": "如果只求和、最值、计数，通常没必要完整存矩阵。",
        "code": code(
            """
            import sys
            input = sys.stdin.readline

            n, m = map(int, input().split())
            ans = 0
            for _ in range(n):
                ans += sum(map(int, input().split()))
            print(ans)
            """
        ),
    },
    {
        "no": 9,
        "title": "多组二维数组，T 组形式",
        "pattern": "T 组 + 二维数组",
        "summary": "二维矩阵版本的多测输入。",
        "tip": "这类题重点不是算法，而是别把循环层数写乱。",
        "code": code(
            """
            import sys
            input = sys.stdin.readline

            t = int(input())
            for _ in range(t):
                n, m = map(int, input().split())
                ans = 0
                for _ in range(n):
                    ans += sum(map(int, input().split()))
                print(ans)
            """
        ),
    },
    {
        "no": 10,
        "title": "单组字符串倒置",
        "pattern": "长度 + 字符串",
        "summary": "最常见字符串输入输出模板。",
        "tip": "很多题给了 `n`，但 Python 里其实不一定非要用它。",
        "code": code(
            """
            import sys
            input = sys.stdin.readline

            n = int(input())
            s = input().strip()
            print(s[::-1])
            """
        ),
    },
    {
        "no": 11,
        "title": "多组字符串倒置，T 组形式",
        "pattern": "T 组 + 字符串",
        "summary": "和第 10 题完全同模版，只是外面多一层循环。",
        "tip": "这类题面试时重点是别犯低级输入错误。",
        "code": code(
            """
            import sys
            input = sys.stdin.readline

            t = int(input())
            for _ in range(t):
                n = int(input())
                s = input().strip()
                print(s[::-1])
            """
        ),
    },
    {
        "no": 12,
        "title": "单组二维字符数组，行列都倒置",
        "pattern": "字符矩阵",
        "summary": "行倒序 + 每行字符倒序。",
        "tip": "如果题目只要求输出结果，不一定要转成二维列表。",
        "code": code(
            """
            import sys
            input = sys.stdin.readline

            n, m = map(int, input().split())
            rows = [input().strip() for _ in range(n)]
            for row in rows[::-1]:
                print(row[::-1])
            """
        ),
    },
    {
        "no": 13,
        "title": "多组带空格字符串，去空格后倒置",
        "pattern": "字符串包含空格",
        "summary": "这一类题最容易因为错误使用 `split()` 而丢空格。",
        "tip": "一定要用 `rstrip(\"\\n\")` 保留正文中的空格。",
        "code": code(
            """
            import sys
            input = sys.stdin.readline

            t = int(input())
            for _ in range(t):
                n = int(input())
                s = input().rstrip("\\n")
                print(s.replace(" ", "")[::-1])
            """
        ),
    },
    {
        "no": 14,
        "title": "保留 3 位小数",
        "pattern": "格式化输出",
        "summary": "小数保留位数是 OJ 的经典格式题。",
        "tip": "Python 最稳的写法就是 f-string。",
        "code": code(
            """
            import sys
            input = sys.stdin.readline

            x = float(input())
            print(f"{x:.3f}")
            """
        ),
    },
    {
        "no": 15,
        "title": "补前导零到 9 位",
        "pattern": "整数格式化",
        "summary": "字符串格式化题，常见于签到或基础 IO 练习。",
        "tip": "记住 `:09d` 表示不够 9 位前面补 0。",
        "code": code(
            """
            import sys
            input = sys.stdin.readline

            n = int(input())
            print(f"{n:09d}")
            """
        ),
    },
    {
        "no": 16,
        "title": "YES / NO 判断",
        "pattern": "SPJ 大小写宽松",
        "summary": "奇偶判断 + 特殊判题。",
        "tip": "SPJ 常允许 `Yes`、`YES`、`yes` 等不同大小写。",
        "code": code(
            """
            import sys
            input = sys.stdin.readline

            n = int(input())
            print("YES" if n % 2 else "NO")
            """
        ),
    },
    {
        "no": 17,
        "title": "浮点误差判定",
        "pattern": "SPJ 浮点数",
        "summary": "结果误差在允许范围内即可通过，不要求和样例完全一致。",
        "tip": "这类题通常不需要刻意卡格式，直接输出数值即可。",
        "code": code(
            """
            import sys
            import math
            input = sys.stdin.readline

            r = int(input())
            print(math.pi * r * r)
            """
        ),
    },
    {
        "no": 18,
        "title": "构造数组，元素和为 m",
        "pattern": "SPJ 构造题",
        "summary": "答案不唯一，只要满足条件就能过。",
        "tip": "最简单构造是前 `n-1` 个都放 1，最后一个补足总和。",
        "code": code(
            """
            import sys
            input = sys.stdin.readline

            n, m = map(int, input().split())
            ans = [1] * (n - 1) + [m - (n - 1)]
            print(*ans)
            """
        ),
    },
]


def render_markdown() -> str:
    lines: list[str] = []
    lines.append(f"# {TITLE}")
    lines.append("")
    lines.append(SUBTITLE)
    lines.append("")
    lines.append(f"生成日期：{date.today().isoformat()}")
    lines.append("")
    lines.append("## 使用方式")
    lines.append("")
    for item in USAGE_GUIDE:
        lines.append(f"- {item}")
    lines.append("")
    lines.append("## 复习节奏")
    lines.append("")
    for item in ROADMAP:
        lines.append(f"- **{item['phase']}**：{item['focus']}。目标：{item['goal']}")
    lines.append("")
    lines.append("## 常见复杂度速查")
    lines.append("")
    lines.append("| 结构 / 算法 | 查询 | 修改 | 备注 |")
    lines.append("| --- | --- | --- | --- |")
    for row in COMPLEXITY_ROWS:
        lines.append(f"| {row[0]} | {row[1]} | {row[2]} | {row[3]} |")
    lines.append("")
    lines.append("## Python 常用库")
    lines.append("")
    lines.append("| 工具 | 用途 | 面试提醒 |")
    lines.append("| --- | --- | --- |")
    for row in PYTHON_LIBS:
        lines.append(f"| `{row[0]}` | {row[1]} | {row[2]} |")
    lines.append("")
    lines.append("## C++ / STL 常用库")
    lines.append("")
    lines.append("| 工具 | 用途 | 面试提醒 |")
    lines.append("| --- | --- | --- |")
    for row in CPP_LIBS:
        lines.append(f"| `{row[0]}` | {row[1]} | {row[2]} |")
    lines.append("")
    lines.append("## OJ 在线编程输入输出速查")
    lines.append("")
    for item in OJ_QUICK_TIPS:
        lines.append(f"- {item}")
    lines.append("")
    for item in OJ_TEMPLATES:
        lines.append(f"### {item['no']}. {item['title']}")
        lines.append("")
        lines.append(f"- 模式：{item['pattern']}")
        lines.append(f"- 说明：{item['summary']}")
        lines.append(f"- 提醒：{item['tip']}")
        lines.append("")
        lines.append("```python")
        lines.append(item["code"])
        lines.append("```")
        lines.append("")
    lines.append("## 题型导航")
    lines.append("")
    for topic in TOPICS:
        tags = " / ".join(topic["tags"])
        lines.append(f"- [{topic['priority']}] **{topic['title']}**：{topic['summary']} 关键词：{tags}")
    lines.append("")

    for topic in TOPICS:
        lines.append(f"## [{topic['priority']}] {topic['title']}")
        lines.append("")
        lines.append(topic["summary"])
        lines.append("")
        lines.append("### 识别信号")
        lines.append("")
        for item in topic["signals"]:
            lines.append(f"- {item}")
        lines.append("")
        lines.append("### 核心要点")
        lines.append("")
        for item in topic["key_points"]:
            lines.append(f"- {item}")
        lines.append("")
        lines.append("### 常见坑")
        lines.append("")
        for item in topic["pitfalls"]:
            lines.append(f"- {item}")
        if topic.get("python"):
            lines.append("")
            lines.append("### Python 模板")
            lines.append("")
            lines.append("```python")
            lines.append(topic["python"])
            lines.append("```")
        if topic.get("cpp"):
            lines.append("")
            lines.append("### C++ 模板")
            lines.append("")
            lines.append("```cpp")
            lines.append(topic["cpp"])
            lines.append("```")
        lines.append("")
        lines.append("### 例题")
        lines.append("")
        for problem in topic["examples"]:
            lines.append(f"- `{problem['id']}` {problem['title']} [{problem['level']}]：{problem['focus']}")
        lines.append("")

    lines.append("## 低频但可能加分的主题")
    lines.append("")
    for item in LOW_FREQUENCY:
        lines.append(f"- {item}")
    lines.append("")
    lines.append("## 参考资源")
    lines.append("")
    for source in SOURCES:
        lines.append(f"- [{source['title']}]({source['url']})：{source['used_for']}")
    lines.append("")
    return "\n".join(lines)


def render_card(topic: dict[str, object]) -> str:
    examples = "\n".join(
        f"<li><span class='problem-id'>{escape(item['id'])}</span> "
        f"<strong>{escape(item['title'])}</strong> "
        f"<span class='level'>{escape(item['level'])}</span> "
        f"<span class='focus'>{escape(item['focus'])}</span></li>"
        for item in topic["examples"]
    )
    tags = "".join(f"<span class='tag'>{escape(tag)}</span>" for tag in topic["tags"])
    search_blob = " ".join(
        [
            str(topic["title"]),
            str(topic["summary"]),
            " ".join(topic["tags"]),
            " ".join(str(x) for x in topic["signals"]),
            " ".join(f"{x['id']} {x['title']} {x['focus']}" for x in topic["examples"]),
        ]
    ).lower()
    signals = "".join(f"<li>{escape(item)}</li>" for item in topic["signals"])
    key_points = "".join(f"<li>{escape(item)}</li>" for item in topic["key_points"])
    pitfalls = "".join(f"<li>{escape(item)}</li>" for item in topic["pitfalls"])
    python_block = ""
    cpp_block = ""
    if topic.get("python"):
        python_block = (
            "<div class='code-col'><h4>Python</h4><pre><code>"
            + escape(str(topic["python"]))
            + "</code></pre></div>"
        )
    if topic.get("cpp"):
        cpp_block = (
            "<div class='code-col'><h4>C++ / STL</h4><pre><code>"
            + escape(str(topic["cpp"]))
            + "</code></pre></div>"
        )
    return f"""
<details class="topic-card" id="{escape(str(topic["slug"]))}" data-priority="{escape(str(topic["priority"]))}" data-search="{escape(search_blob)}">
  <summary>
    <div class="summary-main">
      <span class="badge">{escape(str(topic["priority"]))}</span>
      <h3>{escape(str(topic["title"]))}</h3>
    </div>
    <p>{escape(str(topic["summary"]))}</p>
    <div class="tag-row">{tags}</div>
  </summary>
  <div class="card-content">
    <div class="info-grid">
      <section>
        <h4>识别信号</h4>
        <ul>{signals}</ul>
      </section>
      <section>
        <h4>核心要点</h4>
        <ul>{key_points}</ul>
      </section>
      <section>
        <h4>常见坑</h4>
        <ul>{pitfalls}</ul>
      </section>
      <section>
        <h4>例题</h4>
        <ul class="problem-list">{examples}</ul>
      </section>
    </div>
    <div class="code-grid">
      {python_block}
      {cpp_block}
    </div>
  </div>
</details>
"""


def render_oj_card(item: dict[str, object]) -> str:
    return f"""
<article class="oj-card">
  <div class="oj-head">
    <span class="oj-no">{escape(str(item["no"]))}</span>
    <div>
      <h3>{escape(str(item["title"]))}</h3>
      <p class="oj-pattern">{escape(str(item["pattern"]))}</p>
    </div>
  </div>
  <p>{escape(str(item["summary"]))}</p>
  <p class="oj-tip"><strong>提醒：</strong>{escape(str(item["tip"]))}</p>
  <pre><code>{escape(str(item["code"]))}</code></pre>
</article>
"""


def render_html() -> str:
    topic_cards = "\n".join(render_card(topic) for topic in TOPICS)
    oj_cards = "\n".join(render_oj_card(item) for item in OJ_TEMPLATES)
    nav_links = "\n".join(
        [
            "<a href='#oj-io'><span>OJ</span>输入输出模板</a>",
            *[
                f"<a href='#{escape(topic['slug'])}'><span>{escape(topic['priority'])}</span>{escape(topic['title'])}</a>"
                for topic in TOPICS
            ],
        ]
    )
    roadmap_rows = "\n".join(
        f"<article class='phase'><h3>{escape(item['phase'])}</h3><p>{escape(item['focus'])}</p><strong>{escape(item['goal'])}</strong></article>"
        for item in ROADMAP
    )
    py_rows = "\n".join(
        f"<tr><td><code>{escape(row[0])}</code></td><td>{escape(row[1])}</td><td>{escape(row[2])}</td></tr>"
        for row in PYTHON_LIBS
    )
    cpp_rows = "\n".join(
        f"<tr><td><code>{escape(row[0])}</code></td><td>{escape(row[1])}</td><td>{escape(row[2])}</td></tr>"
        for row in CPP_LIBS
    )
    complexity_rows = "\n".join(
        f"<tr><td>{escape(row[0])}</td><td>{escape(row[1])}</td><td>{escape(row[2])}</td><td>{escape(row[3])}</td></tr>"
        for row in COMPLEXITY_ROWS
    )
    source_rows = "\n".join(
        f"<li><a href='{escape(item['url'])}' target='_blank' rel='noreferrer'>{escape(item['title'])}</a><span>{escape(item['used_for'])}</span></li>"
        for item in SOURCES
    )
    oj_tips = "".join(f"<li>{escape(item)}</li>" for item in OJ_QUICK_TIPS)
    low_frequency = "".join(f"<li>{escape(item)}</li>" for item in LOW_FREQUENCY)
    total_problems = sum(len(topic["examples"]) for topic in TOPICS)
    p0_count = sum(topic["priority"] == "P0" for topic in TOPICS)
    p1_count = sum(topic["priority"] == "P1" for topic in TOPICS)
    p2_count = sum(topic["priority"] == "P2" for topic in TOPICS)
    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{escape(TITLE)}</title>
  <style>
    :root {{
      --bg: #f6f1e8;
      --paper: #fffdf8;
      --ink: #1f2b38;
      --muted: #607080;
      --accent: #c56a2d;
      --teal: #2e6f6d;
      --line: #d9ccb7;
      --shadow: 0 18px 45px rgba(39, 53, 66, 0.12);
      --code-bg: #18212b;
      --code-ink: #e9edf1;
    }}
    * {{ box-sizing: border-box; }}
    html {{ scroll-behavior: smooth; }}
    body {{
      margin: 0;
      color: var(--ink);
      background:
        radial-gradient(circle at top left, rgba(197, 106, 45, 0.12), transparent 28%),
        radial-gradient(circle at 100% 0%, rgba(46, 111, 109, 0.1), transparent 22%),
        linear-gradient(180deg, #f3ebdf 0%, var(--bg) 42%, #efe5d5 100%);
      font-family: "Iowan Old Style", "Palatino Linotype", "Book Antiqua", Georgia, serif;
      line-height: 1.65;
    }}
    a {{ color: inherit; }}
    code, pre {{ font-family: "Cascadia Code", "Consolas", "SFMono-Regular", monospace; }}
    .shell {{ max-width: 1400px; margin: 0 auto; padding: 28px; }}
    .hero {{
      background: linear-gradient(140deg, rgba(255, 253, 248, 0.92), rgba(244, 236, 223, 0.95));
      border: 1px solid rgba(201, 167, 135, 0.45);
      box-shadow: var(--shadow);
      border-radius: 32px;
      padding: 34px;
    }}
    .eyebrow {{
      display: inline-block;
      padding: 6px 12px;
      border-radius: 999px;
      background: rgba(197, 106, 45, 0.12);
      color: var(--accent);
      font-size: 0.88rem;
      letter-spacing: 0.08em;
      text-transform: uppercase;
    }}
    h1 {{
      margin: 14px 0 8px;
      font-size: clamp(2rem, 4vw, 3.6rem);
      line-height: 1.05;
      letter-spacing: -0.04em;
    }}
    .hero p {{ margin: 10px 0 0; max-width: 850px; color: #42505e; font-size: 1.05rem; }}
    .stats {{
      margin-top: 26px;
      display: grid;
      gap: 14px;
      grid-template-columns: repeat(auto-fit, minmax(160px, 1fr));
    }}
    .stat {{
      background: rgba(255, 255, 255, 0.72);
      border: 1px solid rgba(217, 204, 183, 0.82);
      border-radius: 18px;
      padding: 16px;
    }}
    .stat strong {{ display: block; font-size: 2rem; line-height: 1; color: var(--teal); }}
    .stat span {{ color: var(--muted); font-size: 0.92rem; }}
    .layout {{
      display: grid;
      gap: 24px;
      grid-template-columns: minmax(0, 280px) minmax(0, 1fr);
      margin-top: 24px;
    }}
    .sidebar {{
      position: sticky;
      top: 20px;
      align-self: start;
      background: rgba(255, 253, 248, 0.9);
      border: 1px solid rgba(217, 204, 183, 0.9);
      border-radius: 24px;
      padding: 20px;
      box-shadow: var(--shadow);
    }}
    .sidebar h2, .content h2 {{ margin: 0 0 12px; font-size: 1.1rem; }}
    .sidebar nav {{
      display: grid;
      gap: 8px;
      max-height: 72vh;
      overflow: auto;
      padding-right: 4px;
    }}
    .sidebar nav a {{
      display: flex;
      gap: 10px;
      align-items: center;
      padding: 10px 12px;
      text-decoration: none;
      background: rgba(255, 255, 255, 0.68);
      border-radius: 14px;
      color: #334150;
    }}
    .sidebar nav span {{
      display: inline-grid;
      place-items: center;
      min-width: 36px;
      height: 28px;
      border-radius: 999px;
      background: rgba(46, 111, 109, 0.1);
      color: var(--teal);
      font-size: 0.8rem;
      font-weight: 700;
    }}
    .content {{ display: grid; gap: 20px; }}
    .panel {{
      background: rgba(255, 253, 248, 0.95);
      border: 1px solid rgba(217, 204, 183, 0.95);
      border-radius: 24px;
      padding: 24px;
      box-shadow: var(--shadow);
    }}
    .guide-list, .bonus-list, .source-list, .oj-tip-list {{ margin: 0; padding-left: 20px; }}
    .guide-list li, .bonus-list li, .oj-tip-list li {{ margin: 10px 0; }}
    .phase-grid {{
      display: grid;
      gap: 14px;
      grid-template-columns: repeat(auto-fit, minmax(210px, 1fr));
    }}
    .phase {{
      padding: 18px;
      border-radius: 18px;
      background: linear-gradient(180deg, rgba(255,255,255,0.82), rgba(250, 243, 233, 0.95));
      border: 1px solid rgba(217, 204, 183, 0.78);
    }}
    .phase h3 {{ margin: 0 0 8px; font-size: 1rem; }}
    .phase p {{ margin: 0 0 10px; color: var(--muted); }}
    .phase strong {{ color: var(--accent); }}
    table {{ width: 100%; border-collapse: collapse; font-size: 0.96rem; }}
    th, td {{
      text-align: left;
      padding: 12px 10px;
      border-bottom: 1px solid rgba(217, 204, 183, 0.75);
      vertical-align: top;
    }}
    th {{ color: var(--teal); font-weight: 700; }}
    .tools-grid {{
      display: grid;
      gap: 18px;
      grid-template-columns: repeat(auto-fit, minmax(320px, 1fr));
    }}
    .oj-grid {{
      display: grid;
      gap: 16px;
      grid-template-columns: repeat(auto-fit, minmax(320px, 1fr));
    }}
    .oj-card {{
      padding: 18px;
      border-radius: 18px;
      background: linear-gradient(180deg, rgba(255,255,255,0.82), rgba(250, 243, 233, 0.95));
      border: 1px solid rgba(217, 204, 183, 0.78);
    }}
    .oj-head {{
      display: flex;
      gap: 12px;
      align-items: flex-start;
      margin-bottom: 10px;
    }}
    .oj-no {{
      display: inline-grid;
      place-items: center;
      min-width: 34px;
      height: 34px;
      border-radius: 999px;
      background: rgba(197, 106, 45, 0.14);
      color: var(--accent);
      font-weight: 700;
    }}
    .oj-card h3 {{
      margin: 0;
      font-size: 1.02rem;
    }}
    .oj-pattern {{
      margin: 2px 0 0;
      color: var(--teal);
      font-size: 0.9rem;
      font-weight: 700;
    }}
    .oj-tip {{
      color: var(--muted);
      margin-bottom: 10px;
    }}
    .oj-card pre {{
      border-radius: 16px;
      background: var(--code-bg);
      margin-top: 10px;
    }}
    .filters {{
      display: flex;
      gap: 10px;
      flex-wrap: wrap;
      align-items: center;
      margin-bottom: 16px;
    }}
    .search {{
      flex: 1;
      min-width: 240px;
      padding: 14px 16px;
      border-radius: 16px;
      border: 1px solid rgba(201, 167, 135, 0.65);
      background: rgba(255, 255, 255, 0.8);
      font-size: 1rem;
      color: var(--ink);
    }}
    .button {{
      padding: 11px 14px;
      border-radius: 14px;
      border: 1px solid rgba(201, 167, 135, 0.65);
      background: rgba(255, 255, 255, 0.78);
      color: var(--ink);
      cursor: pointer;
    }}
    .button.active {{ border-color: rgba(46, 111, 109, 0.6); background: rgba(46, 111, 109, 0.12); }}
    .topic-card {{
      border: 1px solid rgba(217, 204, 183, 0.9);
      border-radius: 22px;
      background: linear-gradient(180deg, rgba(255,255,255,0.88), rgba(249, 243, 232, 0.96));
      overflow: hidden;
      box-shadow: var(--shadow);
    }}
    .topic-card summary {{ list-style: none; cursor: pointer; padding: 22px 22px 18px; }}
    .topic-card summary::-webkit-details-marker {{ display: none; }}
    .summary-main {{ display: flex; gap: 14px; align-items: center; flex-wrap: wrap; }}
    .summary-main h3 {{ margin: 0; font-size: 1.3rem; }}
    .topic-card summary p {{ margin: 10px 0 0; color: #4d5c6b; }}
    .badge {{
      display: inline-grid;
      place-items: center;
      min-width: 48px;
      height: 30px;
      border-radius: 999px;
      background: rgba(197, 106, 45, 0.14);
      color: var(--accent);
      font-weight: 700;
      font-size: 0.86rem;
    }}
    .tag-row {{ display: flex; gap: 8px; flex-wrap: wrap; margin-top: 14px; }}
    .tag {{
      padding: 5px 10px;
      border-radius: 999px;
      background: rgba(46, 111, 109, 0.09);
      color: var(--teal);
      font-size: 0.84rem;
    }}
    .card-content {{ padding: 0 22px 22px; }}
    .info-grid {{
      display: grid;
      gap: 16px;
      grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
    }}
    .info-grid section {{
      padding: 16px;
      border-radius: 18px;
      background: rgba(255, 255, 255, 0.76);
      border: 1px solid rgba(217, 204, 183, 0.7);
    }}
    .info-grid h4 {{ margin: 0 0 10px; font-size: 0.98rem; color: var(--teal); }}
    .info-grid ul {{ margin: 0; padding-left: 18px; }}
    .info-grid li {{ margin: 8px 0; }}
    .problem-list {{ list-style: none; padding: 0; }}
    .problem-list li {{
      margin: 10px 0;
      padding: 10px 12px;
      border-radius: 12px;
      background: rgba(246, 241, 232, 0.92);
    }}
    .problem-id {{ display: inline-block; min-width: 40px; color: var(--accent); }}
    .level {{ margin-left: 8px; color: var(--teal); font-weight: 700; font-size: 0.85rem; }}
    .focus {{ display: block; color: var(--muted); font-size: 0.92rem; margin-top: 4px; }}
    .code-grid {{
      display: grid;
      gap: 16px;
      grid-template-columns: repeat(auto-fit, minmax(320px, 1fr));
      margin-top: 16px;
    }}
    .code-col {{
      border-radius: 18px;
      overflow: hidden;
      border: 1px solid rgba(24, 33, 43, 0.18);
      background: var(--code-bg);
    }}
    .code-col h4 {{
      margin: 0;
      padding: 12px 14px;
      background: rgba(255, 255, 255, 0.06);
      color: #ffd9c0;
      font-size: 0.95rem;
    }}
    pre {{
      margin: 0;
      padding: 16px;
      overflow: auto;
      color: var(--code-ink);
      font-size: 0.88rem;
      line-height: 1.55;
    }}
    .source-list {{ display: grid; gap: 10px; list-style: none; padding: 0; margin: 0; }}
    .source-list li {{
      display: grid;
      gap: 4px;
      padding: 14px 16px;
      border-radius: 16px;
      background: rgba(255, 255, 255, 0.8);
      border: 1px solid rgba(217, 204, 183, 0.8);
    }}
    .source-list a {{ font-weight: 700; color: var(--teal); text-decoration: none; }}
    .source-list span, .footer-note {{ color: var(--muted); font-size: 0.92rem; }}
    @media (max-width: 980px) {{
      .layout {{ grid-template-columns: 1fr; }}
      .sidebar {{ position: static; }}
    }}
    @media (max-width: 640px) {{
      .shell {{ padding: 16px; }}
      .hero, .panel {{ padding: 18px; }}
      .topic-card summary {{ padding: 18px 18px 14px; }}
      .card-content {{ padding: 0 18px 18px; }}
    }}
  </style>
</head>
<body>
  <div class="shell">
    <section class="hero">
      <span class="eyebrow">Interview Review Kit</span>
      <h1>{escape(TITLE)}</h1>
      <p>{escape(SUBTITLE)}</p>
      <div class="stats">
        <div class="stat"><strong>{len(TOPICS)}</strong><span>主题卡片</span></div>
        <div class="stat"><strong>{total_problems}</strong><span>代表题目</span></div>
        <div class="stat"><strong>{p0_count}</strong><span>P0 必会主题</span></div>
        <div class="stat"><strong>{p1_count}</strong><span>P1 高频进阶</span></div>
        <div class="stat"><strong>{p2_count}</strong><span>P2 加分主题</span></div>
      </div>
    </section>

    <div class="layout">
      <aside class="sidebar">
        <h2>快速导航</h2>
        <nav>{nav_links}</nav>
      </aside>

      <main class="content">
        <section class="panel">
          <h2>怎么用这份资料</h2>
          <ul class="guide-list">
            {"".join(f"<li>{escape(item)}</li>" for item in USAGE_GUIDE)}
          </ul>
        </section>

        <section class="panel">
          <h2>推荐复习节奏</h2>
          <div class="phase-grid">{roadmap_rows}</div>
        </section>

        <section class="panel">
          <h2>复杂度速查</h2>
          <table>
            <thead><tr><th>结构 / 算法</th><th>查询</th><th>修改</th><th>备注</th></tr></thead>
            <tbody>{complexity_rows}</tbody>
          </table>
        </section>

        <section class="panel">
          <h2>语言与库速查</h2>
          <div class="tools-grid">
            <div>
              <h3>Python</h3>
              <table>
                <thead><tr><th>工具</th><th>用途</th><th>提醒</th></tr></thead>
                <tbody>{py_rows}</tbody>
              </table>
            </div>
            <div>
              <h3>C++ / STL</h3>
              <table>
                <thead><tr><th>工具</th><th>用途</th><th>提醒</th></tr></thead>
                <tbody>{cpp_rows}</tbody>
              </table>
            </div>
          </div>
        </section>

        <section class="panel" id="oj-io">
          <h2>OJ 输入输出速查</h2>
          <ul class="oj-tip-list">{oj_tips}</ul>
          <p class="footer-note">这一部分适合牛客、ACM/OJ、笔试在线编程签到题。核心是先识别输入模式，再套模板。</p>
        </section>

        <section class="panel">
          <h2>OJ 输入输出 18 模板</h2>
          <div class="oj-grid">{oj_cards}</div>
        </section>

        <section class="panel">
          <h2>主题搜索</h2>
          <div class="filters">
            <input id="search" class="search" type="search" placeholder="搜索算法名、关键词、例题号、例题标题，按 / 可快速聚焦">
            <button class="button active" data-filter="ALL">全部</button>
            <button class="button" data-filter="P0">P0</button>
            <button class="button" data-filter="P1">P1</button>
            <button class="button" data-filter="P2">P2</button>
            <button class="button" id="open-all">展开全部</button>
            <button class="button" id="close-all">收起全部</button>
          </div>
          <p class="footer-note">搜索范围覆盖：主题名、关键词、识别信号、LeetCode 题号与标题。</p>
        </section>

        {topic_cards}

        <section class="panel">
          <h2>低频但可能加分的主题</h2>
          <ul class="bonus-list">{low_frequency}</ul>
        </section>

        <section class="panel">
          <h2>参考资源</h2>
          <ul class="source-list">{source_rows}</ul>
          <p class="footer-note">资料结构参考了 LeetCode 官方题单、OI Wiki、cp-algorithms 和语言官方文档，再按面试复习视角重新整理与压缩。</p>
        </section>
      </main>
    </div>
  </div>

  <script>
    const cards = [...document.querySelectorAll('.topic-card')];
    const searchInput = document.getElementById('search');
    const buttons = [...document.querySelectorAll('[data-filter]')];
    const openAll = document.getElementById('open-all');
    const closeAll = document.getElementById('close-all');
    let currentFilter = 'ALL';

    function applyFilters() {{
      const query = searchInput.value.trim().toLowerCase();
      cards.forEach((card) => {{
        const matchesText = !query || card.dataset.search.includes(query);
        const matchesPriority = currentFilter === 'ALL' || card.dataset.priority === currentFilter;
        card.style.display = matchesText && matchesPriority ? '' : 'none';
      }});
    }}

    buttons.forEach((button) => {{
      button.addEventListener('click', () => {{
        currentFilter = button.dataset.filter;
        buttons.forEach((btn) => btn.classList.toggle('active', btn === button));
        applyFilters();
      }});
    }});

    searchInput.addEventListener('input', applyFilters);
    openAll.addEventListener('click', () => cards.forEach((card) => card.open = true));
    closeAll.addEventListener('click', () => cards.forEach((card) => card.open = false));

    document.addEventListener('keydown', (event) => {{
      if (event.key === '/' && document.activeElement !== searchInput) {{
        event.preventDefault();
        searchInput.focus();
      }}
    }});

    applyFilters();
  </script>
</body>
</html>
"""


def render_sources_note() -> str:
    lines = [
        "# Research Notes: 算法面试复习资料",
        "",
        f"- 生成日期：{date.today().isoformat()}",
        "- 说明：`parallel-web` 脚本需要 `PARALLEL_API_KEY`，当前环境未提供，所以本次改用内置联网检索工具完成资料收集，并把来源整理到本文件。",
        "",
        "## 使用到的网页来源",
        "",
    ]
    for source in SOURCES:
        lines.append(f"- [{source['title']}]({source['url']})：{source['used_for']}")
    lines.append("")
    lines.append("## 本次整理策略")
    lines.append("")
    lines.append("- 用 LeetCode 官方题单确认大厂面试常见题型和代表题。")
    lines.append("- 用 OI Wiki 与 cp-algorithms 补全图论、字符串算法、树状结构和高级 DP。")
    lines.append("- 用 Python 官方文档与 cppreference 校对常用标准库容器。")
    lines.append("- 最终交付重排为“识别信号 + 模板 + 例题”的面试复习结构，而不是单纯百科式罗列。")
    lines.append("")
    return "\n".join(lines)


def main() -> None:
    OUTPUT_MD.write_text(render_markdown(), encoding="utf-8")
    OUTPUT_HTML.write_text(render_html(), encoding="utf-8")
    OUTPUT_SOURCES.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_SOURCES.write_text(render_sources_note(), encoding="utf-8")
    print(f"Wrote {OUTPUT_MD}")
    print(f"Wrote {OUTPUT_HTML}")
    print(f"Wrote {OUTPUT_SOURCES}")


if __name__ == "__main__":
    main()
