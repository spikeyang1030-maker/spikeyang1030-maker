<a href="https://github.com/spikeyang1030-maker/MathDiscovery">
  <picture>
    <source media="(max-width: 600px)" srcset="./orbit-small.png">
    <img width="100%" src="./orbit.png" alt="杨逸飞 · Yifei Yang — MathDiscovery · Control theory and AI-assisted mathematics">
  </picture>
</a>

我在 [**MathDiscovery**](https://github.com/spikeyang1030-maker/MathDiscovery) 记录用 AI 探索数学难题的过程。我负责选题和研究指导，ChatGPT 和 Codex 完成主要推导、写作与形式化。

### 竖屏成片里的另一只大雁去哪了？

[**SpliceBack**](https://github.com/spikeyang1030-maker/spliceback) 从成片和原素材找回可编辑的时间线。手里有横屏原片，就可以找回竖屏画面两侧的内容。视频留在本机。

[**拖动看看框外 →**](https://spikeyang1030-maker.github.io/spliceback/reveal/#zh)　把绿色滑块拉到右边，就能看到另一只大雁。点下方的四个镜头，看看取景框怎样随剪点移动。这段十秒样片也可以在手机上看。

[![竖屏成片和完整的横屏原片，取景框外还有一只大雁](./spliceback-wide.jpg)](https://spikeyang1030-maker.github.io/spliceback/reveal/#zh)

[**用自己的视频 →**](https://spikeyang1030-maker.github.io/spliceback/local/#zh)　在桌面版 Chrome 或 Edge 里选一条成片和对应的原片，点「检查素材」，再重建时间线。也可以[下载离线版](https://spikeyang1030-maker.github.io/spliceback/local/SpliceBack-Local.zip)，解压后断网使用。

[**只改一个关键帧，小雁就入镜了 →**](https://spikeyang1030-maker.github.io/spliceback/keyframes/#zh)　点第 77 帧，看右下角。画面向左移了 60 像素，原本在画外的小雁就出现了。两份工程各渲染了 240 帧，其中 20 帧发生变化。[下载 Shotcut 工程和原片](https://spikeyang1030-maker.github.io/spliceback/wide/SpliceBack-portrait.zip)

[**在桌面浏览器里重建 →**](https://spikeyang1030-maker.github.io/spliceback/wide/?track=1#zh)　选第二段，拖动滑块，核对取景框横移的 240 像素。也可以试试[只补回缺失的 63 帧](https://spikeyang1030-maker.github.io/spliceback/wide/?find=geese#zh)。[实测和限制](https://github.com/spikeyang1030-maker/spliceback/blob/main/docs/landscape.md#follow-a-moving-crop)

[中文说明](https://github.com/spikeyang1030-maker/spliceback/blob/main/README.zh-CN.md) · [18 秒看改剪](https://spikeyang1030-maker.github.io/spliceback/clips/#zh) · [找回被剪掉的声音](https://spikeyang1030-maker.github.io/spliceback/cut/sound/) · [按成品音频剪视频](https://spikeyang1030-maker.github.io/spliceback/audio/)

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
