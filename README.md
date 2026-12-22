# math-writing

在 Codex 中用 `$math-writing` 解题、审阅证明、撰写讲义和研究稿，或翻译中英文数学文本。可以直接在对话里回答，也可以交付 Obsidian 笔记、LaTeX 源码或 PDF。

[安装](#安装) · [使用示例](#使用示例) · [按任务加载的规范](#按任务加载的规范) · [变更记录](CHANGELOG.md)

## 安装

**推荐直接把这段话发给 Codex：**

```text
请从 https://github.com/xsoc1/math-writing 的默认分支安装 math-writing。
仓库根目录就是技能目录。已有安装时，先把旧版备份到技能目录外。
按原目录结构将 manifest.txt 和清单列出的文件复制到 ~/.agents/skills/math-writing/。
完成后检查 Codex 能否识别 math-writing。
```

**手动安装**：

1. [下载 ZIP](https://github.com/xsoc1/math-writing/archive/refs/heads/codex/initial.zip) 并解压，打开含有 `SKILL.md` 的那一层。
2. 创建 `~/.agents/skills/math-writing/`。如果目录已存在，先把旧版备份到技能目录外。把解压出的文件和子目录复制进去，保留子目录里的隐藏文件，跳过根目录的 `AGENTS.md`、`.gitattributes` 和 `.gitignore`。可对照[文件清单](manifest.txt)检查是否有遗漏。
3. 确认入口是 `~/.agents/skills/math-writing/SKILL.md`，中间没有多套一层解压目录。Windows 下对应 `%USERPROFILE%\.agents\skills\math-writing\SKILL.md`。

只给一个项目使用时，把安装位置改为项目根目录下的 `.agents/skills/math-writing/`，两种位置选一处即可。

**确认安装**：在 Codex CLI 或 IDE 扩展里输入 `$`，选择 `math-writing`。也可以用 `/skills` 查看列表。找不到时先检查入口路径，再重启 Codex。参见 [OpenAI 技能说明](https://learn.chatgpt.com/docs/build-skills)。

## 使用示例

在 `$math-writing` 后面直接写任务。例如：

```text
$math-writing 判断函数列 f_n(x) = x^n 在 [0,1) 上是否一致收敛。
先给能写在纸上的标准解答，再解释为什么逐点收敛还不够。
```

**结论：逐点收敛到零，但不一致收敛。** 对每个固定的 $x\in[0,1)$，都有 $x^n\to 0$。但无论 $n$ 多大，都能取 $x_n=2^{-1/n}$，使 $f_n(x_n)=1/2$。因此找不到一个起始下标，使此后每一项在整个区间上都小于 $1/2$。

[示例正文](examples-output/分件交付/幂函数列的收敛.md)还给出了对照：若 $0 \lt a \lt 1$，则函数列在 $[0,a]$ 上一致收敛到零。数表校对另见[交付说明](examples-output/分件交付/幂函数列的收敛_交付说明.md)。

处理已有材料时，附上原稿或指明文件，再说清**改到哪里、保留什么、交付什么**。例如：

- **只审阅**：检查引理 2 的证明。如果有跳步，指出第一处并说明缺少的依据。不要改原稿。
- **局部修订**：只改第三节。沿用原证明路线，补齐交换极限与积分的理由，保留定理编号。
- **单篇讲义**：把这一章写成一篇 Obsidian 讲义。读者学过线性代数，第一次出现商空间时请给一个具体例子。
- **分篇互链**：把这一章做成结构化笔记，保留原讲义。定义和定理分别成篇，在证明用到它们的地方建立双向链接。

只有明确要求制作、续编结构化笔记或逐条分篇互链，才会拆分文件。

更多提示示例：[通用任务](prompts/START.md) · [重编讲义](prompts/LECTURE.md) · [从新书提炼写法](prompts/EXTEND.md)。

## 按任务加载的规范

所有任务都沿用[技能入口](SKILL.md)中的数学语言要求。短答通常只读入口，不必手动指定参考文件。例如，给论文改一处标点只需局部编辑；把中文研究稿译成英文并审查证明，则同时用到双语约定和研究规范。

| 任务 | 按需读取的规范 |
| --- | --- |
| 简答与解题 | [表达方式](SKILL.md#表达方式)：解释先讲直觉，解题先给标准解答。审阅单步推理时，指出依据是否充分。 |
| 证明写作 | [数学正文](references/exposition.md#数学正文)：编排定义、引理和证明。按需查[分支约定](references/branches.md)或[算子构造](references/exposition.md#算子构造)。 |
| 自学讲义 | [入门讲义](references/intro-lecture.md)：按先修知识和运算熟练度决定哪些步骤要展开。 |
| 结构化笔记 | [分篇与互链](references/structured-notes.md)：主动查跨课引用，区分陈述所需定义、推导依据和延伸阅读。涉及 `math-notes` 时再查[阅读站归类](references/structured-notes.md#阅读站归类)和[图谱连线](references/structured-notes.md#证明与推导的连线)。 |
| 中英翻译 | [双语约定](references/bilingual.md)：保留量词、符号、假设和结论强度。 |
| 研究论证 | [命题与证明](references/research-standards.md#命题与证明) · [计算与反例](references/research-standards.md#计算与反例)：区分用试函数估计上界和证明它取得最小值。 |
| 研究综述 | [项目总览与综述](references/research-standards.md#项目总览与综述)：从主问题追到关键归约、已证结论和未解步骤。 |
| 复核与交接 | [复核与引文附录](references/research-standards.md#复核与引文附录)：说明核对的是哪一版、哪些步骤。交接成果时再查[协作与版本](references/research-standards.md#协作与版本)。 |
| Obsidian | [数学引用的超链接](references/typesetting.md#数学引用的超链接)：从证明中引用结论的那句话，链接到对应的标题或段落。 |
| LaTeX&nbsp;与&nbsp;PDF | [PDF 书签与交叉链接](references/typesetting.md#pdf-书签与交叉链接)：按章节组织书签，让定理、公式和题号的引用直达原处。 |
| 提炼写法 | [蒸馏方法](references/distillation.md)：找出一种写法何时有效、何时失效，再用新题材试写。 |

## 模板与工具

- Obsidian：[中文模板](assets/obsidian/Note-zh.md) · [英文模板](assets/obsidian/Note-en.md)
- LaTeX：[中文模板](assets/latex/template-zh.tex) · [英文模板](assets/latex/template-en.tex) · [工具与编译说明](references/tools.md)

日常调用只需给出任务。要在其他工作流中单独取出一节，可在技能根目录用 Python 3 运行：

```sh
python3 scripts/read_section.py "references/research-standards.md#复核与引文附录"
```

Windows 上可将 `python3` 换成 `py -3`。输出包含所选小节及其下级标题；标题缺失或重名时会报错。

<details>
<summary>维护者：检查脚本与样张</summary>

```sh
python3 -m unittest discover -s tests -v
python3 scripts/lint_math.py assets/obsidian/Specimen-zh.md assets/obsidian/Specimen-en.md assets/latex/main-zh.tex assets/latex/main-en.tex
```

脚本检查有限语法和按节读取功能。核读实际输出时，按任务选用[数学语义](tests/regression.md)、[表达与修订](tests/exposition-regression.md)或[讲义案例](tests/lecture-regression.md)。

</details>

本仓库中由 xsoc1 持有版权的原创内容采用 [MIT + NO CLAUDE License (MITNC-1.0)](LICENSE)。第三方内容及依赖仍适用其各自的许可；引用不构成再授权。
