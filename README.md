<a href="https://github.com/spikeyang1030-maker/MathDiscovery">
  <picture>
    <source media="(max-width: 600px)" srcset="./orbit-small.png">
    <img width="100%" src="./orbit.png" alt="杨逸飞 · Yifei Yang — MathDiscovery · Control theory and AI-assisted mathematics">
  </picture>
</a>

我在 [**MathDiscovery**](https://github.com/spikeyang1030-maker/MathDiscovery) 记录用 AI 探索数学难题的过程。我负责选题和研究指导，ChatGPT 和 Codex 完成主要推导、写作与形式化。

### 剪辑工程丢了，能从成片剪回去吗？

**[SpliceBack](https://github.com/spikeyang1030-maker/spliceback)**　在浏览器里对比成片和原素材，找回每个镜头的来源和起始帧，导出可继续修剪的时间线。视频留在本机。

[**看两版剪辑对比 →**](https://spikeyang1030-maker.github.io/spliceback/recut/)　先点「看原剪辑」，再点「加回两秒」。注意灯塔出现时，露营车开到了哪里。

想自己试试，可以在电脑上[打开工具](https://spikeyang1030-maker.github.io/spliceback/)，选中第 05 个镜头，点击「查看入点前画面」。

[![SpliceBack 复原的五个镜头，右侧可回看入点前的素材](https://raw.githubusercontent.com/spikeyang1030-maker/spliceback/v0.2.0/docs/before-cut.png)](https://spikeyang1030-maker.github.io/spliceback/)

用 Shotcut 的渲染引擎测试时，移走成片文件，把最后一段向前拉长两秒。重建视频的 288 帧全部对应到预期素材位置，包括成片里从未出现的 48 帧。[复现实验](https://github.com/spikeyang1030-maker/spliceback/blob/main/docs/export.md#render-the-mlt-project)

[中文使用说明](https://github.com/spikeyang1030-maker/spliceback/blob/main/README.zh-CN.md) · [下载示例工程](https://github.com/spikeyang1030-maker/spliceback/releases/latest/download/SpliceBack-example.zip) · [实拍测试及局限](https://github.com/spikeyang1030-maker/spliceback/blob/main/docs/validation.md)

### 已经在原点，为什么还要绕一圈？

假设从附近任何一点出发，都能在一分钟内回到原点。能否让控制方案随起点连续变化，并且从原点出发时始终使用零控制？ [**读图解 →**](https://github.com/spikeyang1030-maker/MathDiscovery/tree/main/stories/01-control)

**[001　Coron 猜想](https://github.com/spikeyang1030-maker/Coron-Conjecture)**　一个十二维候选反例，待独立审查。 [手稿 PDF](https://github.com/spikeyang1030-maker/Coron-Conjecture/blob/main/paper/main.pdf)

**[002　回路连通性](https://github.com/spikeyang1030-maker/Loop-Connectivity)**　连续选取的五个等价条件，已通过 Lean 4 本地检查。 [查看定理](https://github.com/spikeyang1030-maker/Loop-Connectivity/blob/main/Loops/Theorem.lean#L79-L95)

### 可以动手试的项目

**[两步能走到哪里？](https://github.com/spikeyang1030-maker/two-step-reachability)**　拖动目标点，试着用两次有限推力到达它。把两支箭头的长度都固定成 1，原来够得到的点可能就够不到了。[下载离线图解](https://github.com/spikeyang1030-maker/two-step-reachability/releases/download/v1.0.0/two-step-reachability.html)

**[wheelpair](https://github.com/spikeyang1030-maker/wheelpair)**　新版安装包里文件更多，为什么还会漏掉一个模块？这个命令行工具逐项比较 Python 安装包的文件和命令入口，首次发布也能检查。[复现三个真实案例](https://github.com/spikeyang1030-maker/wheelpair/blob/main/README.zh-CN.md)

### 提交给上游的补丁

| 项目 | 解决的问题 |
| --- | --- |
| [JSXGraph #984](https://github.com/jsxgraph/jsxgraph/pull/984) | 德语坐标轴把 1000 标成了 1。[看四个刻度例子和复现方法](https://github.com/spikeyang1030-maker/spikeyang1030-maker/tree/main/notes/axis-labels) |
| [python-markdown2 #813](https://github.com/trentm/python-markdown2/pull/813) | 只有表头的表格会跨过空行，吞掉下一张表格或带竖线的正文。 |
| [Lean doc-gen4 #459](https://github.com/leanprover/doc-gen4/pull/459) | 文档漏掉了 `protected`，读者难以看出哪些定理仍需带命名空间使用。 |
| [Lean doc-gen4 #460](https://github.com/leanprover/doc-gen4/pull/460) | 先后生成几个库的文档后，查询第一个库可能拿到最后一个库的页面清单。 |
| [Pygments #3667](https://github.com/pygments/pygments/pull/3667) | C 和 C++ 函数参数中的行注释含右括号时，注释里的词可能被当成代码高亮。 |

SpliceBack、两步能走到哪里、wheelpair 和这些补丁的主要实现与测试由 OpenAI Codex 在账号所有者授权下完成。评审和合并状态见各项目的 PR 页面。
