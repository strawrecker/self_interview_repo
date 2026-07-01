# 最后 1 天冲刺计划

适用场景：只剩 1 天，要同时准备算法代码题 + 大厂风格题型 + LLM 大模型工程师面试。

配套主资料：
- [ALGORITHM_REVIEW.md](D:/Doctor/Documents/cl/interview-oj/ALGORITHM_REVIEW.md)
- [index.html](D:/Doctor/Documents/cl/interview-oj/index.html)
- [LLM_ENGINEER_INTERVIEW.md](D:/Doctor/Documents/cl/interview-oj/LLM_ENGINEER_INTERVIEW.md)

## 今天不要做的事

- 不要再开新坑学冷门算法。
- 不要刷很多从没见过的 hard 题。
- 不要纠结某一道题的最优常数优化。
- 不要只看题解不手写。
- 不要只练代码，不练“口述思路 + 复杂度 + 边界”。

## 今天最应该做的事

- 把 P0 主题重新写顺。
- 把 20 到 30 道代表题的“模式识别”记牢。
- 每类题至少手写 1 个模板。
- 准备 2 到 3 个 LLM 工程项目故事。
- 把“我为什么这样设计”练到能直接说出来。

## 时间分配

如果你今天能拿出 12 小时，建议这样切：

### 08:00 - 10:00

- 排序、二分、双指针、滑动窗口。
- 必写：快排、归并、二分左右边界、最长无重复子串、最小覆盖子串。
- 必刷：`912` `215` `704` `33` `3` `76`

### 10:00 - 12:00

- 哈希、前缀和、栈队列、堆。
- 必写：`Two Sum`、`Subarray Sum Equals K`、单调栈、滑动窗口最大值、Top K、双堆中位数。
- 必刷：`1` `560` `739` `239` `347` `295`

### 13:30 - 15:30

- 链表、二叉树、BST、回溯。
- 必写：反转链表、快慢指针、层序遍历、LCA、排列/子集。
- 必刷：`206` `141` `102` `236` `46` `78`

### 15:30 - 17:30

- 图、拓扑排序、并查集、最短路。
- 必写：BFS、DFS、课程表、并查集模板、Dijkstra。
- 必刷：`200` `207` `210` `547` `684` `743`

### 19:00 - 21:00

- DP、贪心、设计题。
- 必写：打家劫舍、网格 DP、0/1 背包思维、LIS、LRU。
- 必刷：`198` `62` `416` `300` `55` `146`

### 21:00 - 23:00

- 看 [LLM_ENGINEER_INTERVIEW.md](D:/Doctor/Documents/cl/interview-oj/LLM_ENGINEER_INTERVIEW.md)。
- 准备以下 6 个问题的口述答案：
- 什么情况下用 RAG，不用微调？
- RAG 答非所问时你怎么排查？
- 如何降低延迟和成本？
- vLLM / TGI / 托管 API 你怎么选？
- 怎样做 LLM 评测？
- 如何防 prompt injection 和错误 tool call？

### 23:00 - 23:30

- 再手写 3 个模板，不看资料：
- 二分边界
- BFS / DFS
- LRU 或并查集

## 最后 1 天必过题单

只刷这些也有价值，覆盖率已经够高：

| 题号 | 题目 | 模式 |
| --- | --- | --- |
| 1 | Two Sum | 哈希 |
| 3 | Longest Substring Without Repeating Characters | 滑动窗口 |
| 11 | Container With Most Water | 双指针 |
| 20 | Valid Parentheses | 栈 |
| 21 | Merge Two Sorted Lists | 链表 |
| 33 | Search in Rotated Sorted Array | 二分 |
| 39 | Combination Sum | 回溯 |
| 46 | Permutations | 回溯 |
| 55 | Jump Game | 贪心 |
| 56 | Merge Intervals | 排序 + 区间 |
| 62 | Unique Paths | 网格 DP |
| 70 | Climbing Stairs | 线性 DP |
| 76 | Minimum Window Substring | 滑动窗口 |
| 102 | Binary Tree Level Order Traversal | BFS |
| 104 | Maximum Depth of Binary Tree | 树 DFS |
| 128 | Longest Consecutive Sequence | 哈希 |
| 141 | Linked List Cycle | 快慢指针 |
| 146 | LRU Cache | 设计题 |
| 198 | House Robber | DP |
| 200 | Number of Islands | 图遍历 |
| 206 | Reverse Linked List | 链表 |
| 207 | Course Schedule | 拓扑排序 |
| 215 | Kth Largest Element in an Array | 堆 / 选择 |
| 236 | Lowest Common Ancestor of a Binary Tree | 树递归 |
| 239 | Sliding Window Maximum | 单调队列 |
| 295 | Find Median from Data Stream | 双堆 |
| 300 | Longest Increasing Subsequence | LIS |
| 347 | Top K Frequent Elements | 哈希 + 堆 |
| 416 | Partition Equal Subset Sum | 0/1 背包 |
| 560 | Subarray Sum Equals K | 前缀和 + 哈希 |
| 684 | Redundant Connection | 并查集 |
| 743 | Network Delay Time | 最短路 |

## 公司风格速查

说明：这一部分是基于公开题单、常见面经分享和岗位风格做的经验归纳，不是任何公司的官方说明。

| 公司 | 常见风格 | 你该优先练什么 | 代表题 |
| --- | --- | --- | --- |
| 字节跳动 | 节奏快，常见中等题变形快问快写 | 数组、字符串、滑动窗口、哈希、堆、二分、设计题 | `3` `76` `215` `239` `347` `146` |
| 腾讯 | 比较均衡，树图题和数据结构感更强 | 树、图、DFS/BFS、拓扑、DP、基础设计题 | `102` `236` `200` `207` `124` `146` |
| 阿里 / 淘天 / 蚂蚁 | 工程味更重，常问 trade-off | 哈希、堆、区间、DP、设计题、系统设计表达 | `56` `215` `295` `347` `146` `743` |
| 美团 | 调度、路径、图、堆、业务建模题常见 | BFS、最短路、差分、贪心、DP | `1094` `743` `1631` `55` `322` |
| 拼多多 | 更爱考思维转化和边界，容易有一点“卡人”味道 | 二分答案、贪心、前缀和、位运算、数学、LIS | `875` `560` `50` `300` `42` |
| 百度 / 搜索推荐 | 字符串、Trie、Top K、图和排序都常见 | Trie、字符串匹配、哈希、堆、图 | `208` `212` `347` `127` `28` |
| Google / Meta | 更看重模式抽象和沟通，不一定只看题解最优模板 | 树、图、区间、设计题、复杂度解释 | `56` `124` `236` `146` `297` |
| Microsoft | 偏稳，重视基础数据结构和可维护代码 | 链表、树、哈希、BFS/DFS、DP | `206` `102` `1` `200` `198` |

## 如果目标岗位是 LLM 大模型工程师

算法题仍然不能丢，但优先级可以这样看：

- LLM 应用 / Agent 工程师：算法 40%，工程与系统设计 40%，模型知识 20%。
- LLM 推理 / Serving 工程师：算法 30%，系统与性能 50%，模型推理知识 20%。
- LLM 平台 / RAG 工程师：算法 30%，后端工程 35%，检索与评测 35%。
- LLM 训练 / 对齐工程师：算法 25%，训练与数据 45%，模型原理 30%。

今晚的 LLM 面试最低限度要会说清这些关键词：

- tokenizer、context window、KV cache、prefill、decode
- RAG、embedding、vector store、rerank、chunking
- function calling、structured outputs、tools、agent trace
- vLLM、continuous batching、paged KV cache、quantization
- SFT、LoRA、QLoRA、DPO、GRPO、evals
- prompt injection、guardrails、approval、observability

## 面试时的口述模板

### 先讲思路

1. 这题我先判断属于什么模式。
2. 先给一个直接思路，再看能不能优化。
3. 我会先定义状态 / 数据结构，再写主流程。

### 再讲复杂度

1. 时间复杂度是多少。
2. 空间复杂度是多少。
3. 为什么不能再简单降一个量级。

### 最后讲边界

1. 空数组 / 空字符串 / 空树。
2. 重复元素。
3. 全负数 / 全相等 / 只有一个元素。
4. 下标越界和整数溢出。

## 最后 30 分钟复盘清单

- 我能不能不看资料写出二分模板。
- 我能不能不看资料写出 BFS / DFS。
- 我能不能说清楚堆、哈希、红黑树、并查集的复杂度。
- 我能不能把 LRU 的设计讲明白。
- 我能不能解释 RAG 和微调的区别。
- 我能不能讲出一个真实的性能优化案例。
