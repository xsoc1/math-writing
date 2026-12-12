# math-writing

用 LaTeX 或 Obsidian Markdown 写中英文数学。当前候选版 `0.3.0-candidate.8` 让读者先看见本节要证的结论，再沿编号定义和引理核对证明；构造交代算子的作用空间和参数依赖，校订按请求区分局部修改与全文排查。PDF 与 Obsidian 都在实际用到结论的地方提供可核对的跳转。和用户对话默认先用简单的话讲明白。有实质交接事项时随稿另附[交付说明](SKILL.md#正文与交付说明)。

示例：[幂函数列的收敛](examples-output/分件交付/幂函数列的收敛.md) · [供排印者使用的交付说明](examples-output/分件交付/幂函数列的收敛_交付说明.md)。

## 入口

先读 `SKILL.md`。一般任务使用 `prompts/START.md`；重编入门讲义使用 `prompts/LECTURE.md`，并加载 `references/intro-lecture.md`。新增规则的依据和边界见 `references/failure-case-lie.md`，长讲义编辑回归案例见 `tests/lecture-regression.md`。

向工作模型提供整个目录，保留主文件引用的参考资料。目录名和技能名均为 `math-writing`。早期安装与发布经过见 [v0.2 部署记录](validation/DEPLOYMENT.md)。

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

12 项脚本测试与 13 项长讲义编辑案例不是同一项验证。后者要求实际检查正文，不能因为案例文件齐全就称为通过。历史 PDF、MathJax 和讲义报告不替代本机重跑，不替代学生理解实验。

本仓库未另行指定开放源代码许可证；公开可读不代表此次维护代作者授予新的许可。
