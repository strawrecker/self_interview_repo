# LLM 大模型工程师面试速查

整理时间：2026-03-14

适用岗位：
- LLM 应用工程师
- Agent / RAG 工程师
- LLM 推理与 Serving 工程师
- LLM 平台工程师
- 大模型训练 / 对齐 / 微调工程师

## 先讲结论

LLM 面试通常不是只问“你会不会调 API”。面试官更关心 4 件事：

- 你能不能把一个 demo 做成可用、可观测、可回滚的系统。
- 你知不知道质量、延迟、成本、安全之间怎么取舍。
- 你会不会做评测，而不是只会凭感觉调 prompt。
- 你遇到 RAG、tool calling、推理延迟、幻觉问题时，能不能系统排查。

## 你至少要覆盖的知识树

### 1. 模型与推理基础

- tokenizer 是什么，为什么 token 数和字符数不同。
- context window 的含义，为什么长上下文会带来成本和延迟。
- prefill 和 decode 的区别。
- KV cache 是什么，为什么能减少重复计算。
- temperature、top_p、top_k、repetition penalty 分别影响什么。
- structured outputs 和 function calling 有什么区别。
- 什么时候要流式输出，什么时候要等完整结果。

### 2. RAG 基础

- 文档摄取：清洗、切块、去重、元数据。
- embedding：嵌入模型选择、维度、成本、吞吐。
- retrieval：向量检索、关键词检索、混合检索、过滤。
- rerank：为什么召回后还要重排。
- context assembly：把哪些片段拼给模型，顺序怎么排。
- response：是否要求引用、是否允许“不知道”。
- eval：不能只看主观好不好，要看命中率、回答正确率、拒答率、延迟、成本。

### 3. Serving 与性能

- 为什么很多团队会用 vLLM、SGLang、llama.cpp、MLX 这类推理框架。
- continuous batching 是什么，为什么能提高吞吐。
- paged KV cache / paged attention 是什么。
- tensor parallel、pipeline parallel、data parallel 的区别。
- quantization 为什么能省显存，代价是什么。
- 什么时候做 caching，缓存 prompt 还是缓存 retrieval 结果。
- 指标至少要盯：TTFT、tokens/s、p95 latency、GPU utilization、error rate、cost per request。

### 4. 微调与对齐

- 先会回答：为什么不直接微调。
- Prompting、RAG、SFT、LoRA、QLoRA、DPO、GRPO 的适用场景。
- LoRA 为什么省资源。
- QLoRA 为什么适合资源受限场景。
- 什么情况下应该做偏好优化，而不是继续堆 SFT 数据。
- 做微调之前为什么应该先有 eval。

### 5. Agent 与安全

- tool calling 的流程是什么。
- function schema 为什么能减少错误调用。
- prompt injection 是怎么发生的。
- 为什么要把不可信文本和系统指令隔离。
- 为什么要做 approval、sandbox、allowlist。
- trace / run log / step-level eval 为什么重要。

### 6. 后端与平台能力

- FastAPI / Python async / queue / retry / timeout / idempotency。
- Redis、Postgres、对象存储、消息队列、向量库。
- Docker、Kubernetes、GPU 调度、配置管理、灰度发布。
- Prometheus / OpenTelemetry / tracing / structured logging。
- rate limit、backpressure、熔断、降级。

## 高频面试问题与答题骨架

### RAG 和微调怎么选

- RAG 更适合补充外部知识、频繁更新知识、要求引用来源的场景。
- 微调更适合改变输出风格、任务格式、领域行为习惯。
- 如果问题是“模型不知道公司私有知识”，通常先做 RAG，不先做微调。
- 如果问题是“模型知道知识，但总是输出格式不稳定”，先看 structured outputs，再看 SFT。

### 为什么 RAG 会答非所问

- chunk 切得不对，召回片段没有完整语义。
- embedding 不适合当前领域。
- 只召回不重排，召回噪声太大。
- prompt 把检索结果埋没了，模型没学会“先看上下文再回答”。
- 没有要求引用和拒答，模型会硬编。

### 你怎么降低延迟

- 换更适合的模型规模，不盲目上大模型。
- 缩短 prompt，减少无效上下文。
- 使用 streaming，让用户先看到首 token。
- 做 retrieval cache / response cache。
- 自建推理时用 continuous batching、KV cache、quantization。
- 并行外部工具调用，减少串行等待。

### 你怎么降低成本

- 把复杂任务拆层：路由、小模型预处理、大模型兜底。
- 缓存高频问答和检索结果。
- 只在必要时检索，不是每个请求都做完整 RAG。
- 控制 max tokens、上下文长度、重试次数。
- 对输出结构化任务优先用 schema，减少反复重试和后处理失败。

### 你怎么做评测

- 先定义任务目标，不同任务指标不同。
- 构建小而准的 gold set。
- 分离 offline eval 和 online metrics。
- 记录失败类型：检索错、工具错、格式错、事实错、拒答错。
- 评测要能回溯到具体输入、检索片段、工具调用和最终回答。

### 你怎么防 prompt injection

- 不可信文本只作为 user / data 输入，不进入系统指令。
- 用 structured outputs 限制下游传递格式。
- tool 使用 allowlist 和 approval。
- 对敏感动作做人类确认或额外校验。
- 加 guardrails、日志、trace grading、异常告警。

### function calling 和 structured outputs 的区别

- function calling 用于让模型决定是否调用工具，并生成工具参数。
- structured outputs 用于让模型按 schema 输出结果。
- 如果你在“连接外部系统”，更多是 function calling。
- 如果你在“给前端一个稳定 JSON”，更多是 structured outputs。

### vLLM 和托管 API 怎么选

- 托管 API 上手快、维护少、模型更新快。
- vLLM 更适合私有模型、自定义部署、吞吐优化、成本压缩。
- 自建的代价是运维、监控、GPU 管理、升级兼容。
- 面试里要会讲 trade-off，不要只说谁更快。

### LoRA 为什么有用

- 它不改动全部权重，而是在部分线性层上加低秩适配器。
- 训练参数更少，显存更省，保存与部署更轻。
- 更适合任务定制、领域适配和多 adapter 管理。

### 量化的代价是什么

- 优点：显存更低、吞吐更高、成本更低。
- 代价：可能损失精度，某些算子或模型支持不完整。
- 4-bit / 8-bit 常见于推理和资源受限微调。

## 典型系统设计题

### 设计一个企业知识库问答系统

你应该主动覆盖这些点：

- 文档接入：PDF、网页、Markdown、Word。
- 解析与清洗：去页眉页脚、表格、重复块。
- chunking：按语义或固定窗口切块。
- 索引：embedding + metadata。
- retrieval：向量检索 + BM25 或 keyword。
- rerank：交叉编码器或轻量重排器。
- generation：引用来源、低置信度拒答。
- eval：query set、hit rate、answer correctness。
- ops：缓存、监控、更新索引、权限控制。

### 设计一个 Agent 工作流

- 明确哪些步骤要用模型，哪些步骤用规则或工具。
- 定义 tool schema。
- 设计失败回退和超时策略。
- 记录全链路 trace。
- 为关键动作加 approval。
- 做 step-level eval，而不是只看最终回答。

## 典型排障题

| 症状 | 常见原因 | 排查方向 |
| --- | --- | --- |
| RAG 命中率低 | chunk 不合理、embedding 不合适、metadata 丢失 | 先看召回结果，不要先改 prompt |
| 回答爱编造 | 没检索到、没引用约束、没拒答机制 | 加 cite 和 abstain 策略 |
| 首 token 太慢 | 模型太大、上下文太长、无 batching | 看 TTFT、prefill 成本 |
| 吞吐低 | GPU 利用不高、请求太碎 | continuous batching、缓存、并发模型 |
| 成本爆炸 | prompt 太长、工具调用太多、重复检索 | 看 token 分布和缓存命中 |
| tool 调错 | schema 模糊、示例不足、无约束 | 缩小 schema、加 examples、加 validation |
| 线上不稳定 | 超时、重试风暴、无幂等 | timeout、backoff、熔断、幂等 key |

## LLM 工程师也常被问的代码题

这些题和真实工程联系最强：

- LRU Cache：缓存与淘汰。
- Top K Frequent Elements：召回与聚合。
- Merge k Sorted Lists：多路合并。
- Sliding Window Maximum：流式窗口统计。
- Trie：前缀检索、词典路由。
- Heap / priority queue：任务调度、Top K、rerank。
- Graph BFS：工作流、状态扩展、最短步数。
- Binary Search：参数调优、答案二分、容量边界。
- Rate limiter：滑动窗口或令牌桶，常见系统设计追问。
- Producer-consumer / async batcher：更贴近服务端工程。

## 项目介绍模板

面试里介绍项目，最好按这个顺序：

1. 场景：解决什么业务问题。
2. baseline：最初方案是什么。
3. 架构：RAG / agent / fine-tuning / serving 怎么拼起来。
4. 难点：质量、延迟、成本、安全里最难的是哪个。
5. 方案：你做了哪些关键改动。
6. 指标：提升了什么，怎么测的。
7. trade-off：牺牲了什么。
8. 落地：监控、回滚、灰度怎么做。

## 面试前最后 90 分钟建议

### 前 30 分钟

- 复习 [LAST_DAY_SPRINT.md](D:/Doctor/Documents/cl/interview-oj/LAST_DAY_SPRINT.md) 里的必做题。
- 再口述一次 RAG 和微调的区别。

### 中间 30 分钟

- 把你自己的 2 个项目故事写成口语版。
- 每个故事都准备一组数字：延迟、成本、准确率、吞吐。

### 最后 30 分钟

- 再看一遍“高频面试问题与答题骨架”。
- 不再学新知识，只做表达压缩。

## 最近查过的官方资料

这些是我为这份速查表额外核对过的官方或准官方资料：

- OpenAI Retrieval: https://developers.openai.com/api/docs/guides/retrieval
- OpenAI Agents SDK: https://developers.openai.com/api/docs/guides/agents-sdk
- OpenAI Agent evals: https://developers.openai.com/api/docs/guides/agent-evals
- OpenAI Structured Outputs: https://developers.openai.com/api/docs/guides/structured-outputs
- OpenAI Safety in building agents: https://developers.openai.com/api/docs/guides/agent-builder-safety
- OpenAI Using tools: https://platform.openai.com/docs/guides/tools/file-search
- vLLM Quickstart: https://docs.vllm.ai/en/v0.11.2/getting_started/quickstart/
- vLLM Paged Attention design note: https://docs.vllm.ai/en/v0.11.2/design/paged_attention/
- Hugging Face TGI docs: https://huggingface.co/docs/text-generation-inference/main/index
- Hugging Face bitsandbytes quantization: https://huggingface.co/docs/transformers/quantization/bitsandbytes
- Hugging Face PEFT / LoRA: https://huggingface.co/docs/peft/main/conceptual_guides/lora
- Hugging Face TRL: https://huggingface.co/docs/trl/v0.17.0/index

## 当前值得记住的几个“面试加分点”

- 截至 2026-03-14，Hugging Face 的 TGI 文档明确写了它已进入 maintenance mode，并推荐继续关注 vLLM、SGLang、llama.cpp、MLX 这类推理引擎。
- 截至 2026-03-14，vLLM 官方文档明确提供 OpenAI-compatible server，用来做 drop-in replacement。
- 截至 2026-03-14，OpenAI 官方文档强调 Retrieval 基于 vector stores，Agent 体系强调 traces、tools、handoffs 和 evals。
- 截至 2026-03-14，OpenAI 官方安全文档强调 structured outputs、tool approvals、trace graders 和 evals 对 agent 安全非常关键。

这几句如果你能自然讲出来，会很像真的做过系统，而不是只背概念。
