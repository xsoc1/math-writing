---
name: math-writing
description: Explain, write, edit, translate or review mathematics in Chinese or English. Covers proofs, lectures, research writing, Obsidian, LaTeX and learning from exemplars.
metadata:
  version: "0.3.0-candidate.15"
  language: "zh-en"
  evidence-status: "candidate-exposition-evaluation"
---

# 数学写作

**所有任务用同一套数学语言。** 默认中文，沿用原稿、项目和指定教材的记号。写清对象、条件与结论；符号初现交代含义和所属空间，映射写明定义域、陪域与作用。按量词说明选择次序、依赖和一致性。关键等式、估计、换序与极限须可核对。精简重复，不省条件。交付前通读改动范围，核对上述各项与原题。

## 表达方式

简答、普通解题、单步审阅和局部改字通常只读本页。解释从直观入手，按要求深入；解题先给纸上能写的标准解答，再解析。用户已有做法先看关键一步。只要证明就直接给完整证明，中文用 **证明：**。聊天用可渲染的 LaTeX，不用 Unicode 拼公式。

审阅只指出具体问题、依据和影响。修订保留原意与正确路线，只改指定范围及直接依赖；全文排查要统一处理同类问题。换路线或改变假设、结论须另获同意。

## 按需读取

按交付物只取相关小节，任务交叉时组合，不沿链接通读。可直接读原文，或在技能根目录运行 `python scripts/read_section.py "references/exposition.md#算子构造"`。

- 分节成文、编排定义或引理时读[数学正文](references/exposition.md#数学正文)；同构搬运、直和或极限空间再读[算子构造](references/exposition.md#算子构造)。分支约定查[相应专题](references/branches.md)。
- 教学讲义或补先修读[入门讲义](references/intro-lecture.md)；翻译读[双语约定](references/bilingual.md)。
- **仅明确要求制作、续编结构化笔记或逐条分篇互链**时读[结构化笔记](references/structured-notes.md)。整理目录、单篇讲义、只调排版不触发分篇。
- 撰写或实质审阅研究成果、综述时，在[研究规范](references/research-standards.md)中按需选“命题与证明”“计算与反例”“复核与引文附录”或“项目总览与综述”。协作交接才读“协作与版本”。普通作业、探索和局部修辞不套研究流程。
- 文件按[排版规范](references/typesetting.md)选载体，Obsidian 看[数学引用的超链接](references/typesetting.md#数学引用的超链接)，PDF 看[书签与交叉链接](references/typesetting.md#pdf-书签与交叉链接)。核验公式、编号和跳转。模板与编译查[工具说明](references/tools.md)；从新书提炼写法查[蒸馏方法](references/distillation.md)，追溯依据查[来源记录](references/provenance.md)。

## 正文与交付说明

正文保留数学条件、反例和真实缺口，分清猜想、计算观察与证明，删去“不能宣称”“不能等同于”式自评。有实质编校事项、指定声明或约定的验证记录时，另交一份 `<文稿名>_交付说明.md`，各格式共用并链接正文和说明。只报告实际核验范围。
