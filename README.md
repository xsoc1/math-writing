# math-writing

用 `$math-writing` 解题、写作、修订、翻译或审阅中英文数学。候选版 `0.3.0-candidate.14` 的[技能入口](SKILL.md)统一所有任务的数学语言要求。简答和局部改字通常只需入口；研究稿、讲义、翻译及排版再选相应小节。需要交接时随稿另附[交付说明](SKILL.md#正文与交付说明)。

示例：[幂函数列的收敛](examples-output/分件交付/幂函数列的收敛.md) · [供排印者使用的交付说明](examples-output/分件交付/幂函数列的收敛_交付说明.md)。

## 入口

直接说需求即可，例如：“`$math-writing` 只看这段推导能否推出一致收敛，保留原稿。”也可选用[通用任务](prompts/START.md)、[重编讲义](prompts/LECTURE.md)或[从新书提炼写法](prompts/EXTEND.md)的示例提示。

要按概念查阅时，可以说：“`$math-writing` 把这一章做成[结构化笔记](references/structured-notes.md)，保留原讲义。”只有明确要求这种分篇形式，才按定义、定理分别成篇。制作或续编时主动查其他课程，只在确有数学依赖的地方双向链接。“整理成一篇 Obsidian 讲义”仍交付一篇。数学知识图谱只收结构化条目，讲义从完整仓库图谱查阅。

完整目录用于安装，无需把所有参考资料贴进对话。早期安装与发布经过见 [v0.2 部署记录](validation/DEPLOYMENT.md)。

## 只读取用得上的一节

其他工作流可以直接引用对应标题。需要把一节取成文本时，在技能根目录运行下面任意一条命令：

```sh
python scripts/read_section.py "references/research-standards.md#复核与引文附录"
python scripts/read_section.py "references/structured-notes.md#阅读站归类"
python scripts/read_section.py "references/typesetting.md#数学引用的超链接"
```

输出保留该节的原文、例子和下级标题，到下一处同级或上级标题为止。标题缺失或重复时会报错。选取一个小节不会自动启用其余流程，也不改变审阅、改稿或发布权限。

## 研究规范

[从命题到复核附录](references/research-standards.md)配有一组试函数例稿：怎样给出一个上界，怎样用反例排除最优性。可直接说：“用 $math-writing 审阅这份研究稿。核对它证明的是否是题中命题，指出哪些计算还不足以支持结论，保留原稿。”

## 早期版本与来源

v0.2 不要求所有文章都变长。研究型证明、参考笔记、教学讲义应采用不同解释程度。入门模式重点是定义和证明依赖闭合、新运算能够复现，以及根据先修知识和运算熟练度分别选择展开量。

现行写作骨架见 `assets/obsidian/Note-zh.md` 和 `assets/latex/template-zh.tex` 及对应英文版。六类短文样张和随包 PDF 是 v0.1 的历史示例；验证记录在 `validation/history-v0.1/`，v0.2 报告见 `validation/REPORT.md`，候选版沿革见[来源记录](references/provenance.md)。本包不分发用户的原书或字体。

原包说明提到的完整李代数讲义不在此仓库中；相关既往报告保留为供稿记录，本次没有重新核读或认证该讲义。

## Codex 使用

将本仓库的技能目录放在用户技能目录 `~/.agents/skills/math-writing`，然后通过 `$math-writing` 调用；保留全部参考文件，而不只复制 SKILL.md。已有安装时先备份，再更新文件，避免覆盖其他技能或已有应用设置。发现位置与更新行为见 [OpenAI 官方技能说明](https://learn.chatgpt.com/docs/build-skills)。

公开仓库地址为 [xsoc1/math-writing](https://github.com/xsoc1/math-writing)。Git 版本管理保留 v0.1 基线与 v0.2 更新，安装副本不包含 .git。

## 检查与证据

```sh
	python -m unittest discover -s tests -v
	python scripts/lint_math.py assets/obsidian/Specimen-zh.md assets/obsidian/Specimen-en.md assets/latex/main-zh.tex assets/latex/main-en.tex
```

脚本测试覆盖有限语法和按标题取用资料。评估技能时，另用[数学语义](tests/regression.md)、[表达与修订](tests/exposition-regression.md)和 [13 项讲义案例](tests/lecture-regression.md)核读实际输出。

本仓库未另行指定开放源代码许可证；公开可读不代表此次维护代作者授予新的许可。
