# 数学表达：用具体内容推进论证

先判断语句是否提供定义、运算、推理依据、适用条件、来源或实际决定。重复归属可合并；必要的数学否定与真实缺口保留。对作者能否作某种宣称的评论，按[正文与交付说明](../SKILL.md#正文与交付说明)处理。

## 任务不同，输出不同

解释、解题、讲义与校订分别按 [技能入口](../SKILL.md#表达方式) 选择输出。结构化任务沿用指定字段：正文讲数学，理由说明具体变化，状态使用既定字段；来源冲突或证明缺口要在受影响的论证处指出。

## 原创对照

函数与数：在迹零对角矩阵上定义 $\alpha_{12}(H)=h_1-h_2$。取 $H_0=\operatorname{diag}(1,-1,0)$，有 $\alpha_{12}(H_0)=2$，且 $[H_0,E_{12}]=2E_{12}$。代入同时说明函数、取值与矩阵向量。

良定义性：设 $N\subseteq\ker f$，$f:M\to P$ 为模同态。若 $m+N=m'+N$，则 $m-m'\in N$，所以 $f(m)-f(m')=f(m-m')=0$。因此 $\bar f(m+N)=f(m)$ 与代表元无关。完整构造再完成线性、因子化和唯一性；不以“应补良定义性”代替证明。

搬运与延拓：给出 Hilbert 空间的正交分解 $M=K_{\mathrm L}\oplus K_{\mathrm R}$ 和从 Hilbert 空间 $K$ 到左块的线性等距同构 $U_{\mathrm L}\colon K\to K_{\mathrm L}$。给定 $A\in\mathcal L(K)$，左块是 $A_{\mathrm L}=U_{\mathrm L}AU_{\mathrm L}^{-1}\in\mathcal L(K_{\mathrm L})$，作用为 $u\mapsto U_{\mathrm L}A(U_{\mathrm L}^{-1}u)$。令 $j\colon K\to M$，$j(x)=(U_{\mathrm L}x,0_{K_{\mathrm R}})$，则 $E=A_{\mathrm L}\oplus0_{\mathcal L(K_{\mathrm R})}$ 满足 $Ej=jA$。若对 $B\in\mathcal L(M)$ 只知 $\|Bj-jA\|\le\varepsilon$，则得到沿 $j$ 的逼近，尚未得到相等。

真实否定：$f_n(x)=\sin(nx)/n$ 在 $\mathbb R$ 上一致收敛于零，但 $f_n'(0)=1$，而极限函数在零点的导数为零。这给出一致收敛下求导与取极限不交换的反例。

真实缺口：只有依赖 $n$ 的上界时，指出“第三步需要与 $n$ 无关的控制，当前估计尚未提供它”，再说明已有结果。不能为语气肯定而断言换序成立。

来源归属：整组补充题集中说明归属；教师题混排或单题导出时保留各题来源。正文无需每题重复“不是教师作业”。

状态回答：源码已经生成而尚未编译，就据实回答。真实状态不是应删的保留语。

**一稿分件交付的例子。** [讲义正文](../examples-output/分件交付/幂函数列的收敛.md)用 $x_n=2^{-1/n}$ 解释 $x^n$ 在 $[0,1)$ 上为何不一致收敛；[给排印者的交付说明](../examples-output/分件交付/幂函数列的收敛_交付说明.md)则并列三位表样与六位复算值，指出原表的哪几位仍待核对。前者解决数学问题，后者交代怎样校表。

英文判断写出依据：`The argument is valid: the kernel is invariant under the given action.` 缺口定位到步骤：`The interchange requires a bound independent of n; the given estimate depends on n.` 不把这些例句作为固定模板。
