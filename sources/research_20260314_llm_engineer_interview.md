# Research Notes: LLM Engineer Interview Prep

- 生成日期：2026-03-14
- 说明：本文件记录本次为 `LAST_DAY_SPRINT.md` 和 `LLM_ENGINEER_INTERVIEW.md` 补充内容时核对过的主要网页来源。

## 核对过的来源

- [LeetCode Top Interview 150](https://leetcode.com/studyplan/top-interview-150/)：继续作为算法高频模式的主参考。
- [LeetCode 75](https://leetcode.com/studyplan/leetcode-75/)：补充 1 天冲刺时的代表题。
- [OpenAI Retrieval](https://developers.openai.com/api/docs/guides/retrieval)：确认 Retrieval / vector stores / semantic search 的官方说法。
- [OpenAI Agents SDK](https://developers.openai.com/api/docs/guides/agents-sdk)：确认 agent 侧 handoffs、tools、traces 的官方描述。
- [OpenAI Agent evals](https://developers.openai.com/api/docs/guides/agent-evals)：确认 eval / trace grading 的官方定位。
- [OpenAI Structured Outputs](https://developers.openai.com/api/docs/guides/structured-outputs)：确认 structured outputs 与 function calling 的区分。
- [OpenAI Safety in building agents](https://developers.openai.com/api/docs/guides/agent-builder-safety)：确认 prompt injection、structured outputs、tool approvals、trace graders 的安全建议。
- [vLLM Quickstart](https://docs.vllm.ai/en/v0.11.2/getting_started/quickstart/)：确认 OpenAI-compatible server 和部署方式。
- [vLLM Paged Attention note](https://docs.vllm.ai/en/v0.11.2/design/paged_attention/)：确认 paged KV cache / paged attention 的官方设计文档存在。
- [Hugging Face TGI](https://huggingface.co/docs/text-generation-inference/main/index)：确认 TGI maintenance mode 与推荐引擎方向。
- [Hugging Face bitsandbytes](https://huggingface.co/docs/transformers/quantization/bitsandbytes)：确认 4-bit / 8-bit 量化、offloading 等官方说明。
- [Hugging Face PEFT / LoRA](https://huggingface.co/docs/peft/main/conceptual_guides/lora)：确认 LoRA / adapter 相关官方文档。
- [Hugging Face TRL](https://huggingface.co/docs/trl/v0.17.0/index)：确认 SFT / DPO / GRPO / Reward Modeling 等后训练名词的官方入口。

## 备注

- “公司风格速查”部分主要是经验归纳，不是来自公司官方文档，因此在正文中已明确标注为推断性总结。
- LLM 工程师相关部分优先采用官方或准官方文档来避免过时信息。
