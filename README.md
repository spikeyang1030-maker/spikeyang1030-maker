<a href="https://github.com/spikeyang1030-maker/MathDiscovery">
  <picture>
    <source media="(max-width: 600px)" srcset="./orbit-small.png">
    <img width="100%" src="./orbit.png" alt="杨逸飞 · Yifei Yang — MathDiscovery · Control theory and AI-assisted mathematics">
  </picture>
</a>

我在 [**MathDiscovery**](https://github.com/spikeyang1030-maker/MathDiscovery) 记录用 AI 探索数学难题的过程。我负责选题和研究指导，ChatGPT 和 Codex 完成主要推导、写作与形式化。

### 剪辑工程丢了，只剩一个 MP4，还能接着剪吗？

[**SpliceBack**](https://github.com/spikeyang1030-maker/spliceback) 在浏览器里找回可编辑的时间线。视频留在本机，支持离线使用。主要开发由 Codex 完成。

[**同一条十秒短片，你会选哪个镜头开场？**](https://spikeyang1030-maker.github.io/spliceback/start/#zh)　点一张图看对应的剪法。四个版本都能下载 MP4 和 Shotcut 工程。

<p><a href="https://spikeyang1030-maker.github.io/spliceback/start/?first=1#zh"><img width="24%" src="https://raw.githubusercontent.com/spikeyang1030-maker/spliceback/fd7d8ae3c6800ab29344d3e447800e5967108599/start/open-1.jpg" alt="让上海夜景先出场"></a><a href="https://spikeyang1030-maker.github.io/spliceback/start/?first=2#zh"><img width="24%" src="https://raw.githubusercontent.com/spikeyang1030-maker/spliceback/fd7d8ae3c6800ab29344d3e447800e5967108599/start/open-2.jpg" alt="让雁群先出场"></a><a href="https://spikeyang1030-maker.github.io/spliceback/start/?first=3#zh"><img width="24%" src="https://raw.githubusercontent.com/spikeyang1030-maker/spliceback/fd7d8ae3c6800ab29344d3e447800e5967108599/start/open-3.jpg" alt="让车站先出场"></a><a href="https://spikeyang1030-maker.github.io/spliceback/start/?first=4#zh"><img width="24%" src="https://raw.githubusercontent.com/spikeyang1030-maker/spliceback/fd7d8ae3c6800ab29344d3e447800e5967108599/start/open-4.jpg" alt="让城市灯火先出场"></a></p>

[**在电脑上亲手剪一次 →**](https://spikeyang1030-maker.github.io/spliceback/split/?order=1#zh)　用 Chrome 或 Edge 打开，雁群镜头已选中。点「移到开头」和「生成静音 MP4」，也可以拖出自己的顺序。

[**如果横屏原片还在 →**](https://spikeyang1030-maker.github.io/spliceback/wide/?reframe=1#zh)　从竖屏成片反查每个镜头的原片、起止帧和取景框。点「试试右边的雁」，让镜头跟着另一只雁走。[看 4.5 秒对照](https://spikeyang1030-maker.github.io/spliceback/wide/reframe-zh.mp4)

[![左边是找回的取景，右边是给另一只雁重做的竖屏镜头。](https://raw.githubusercontent.com/spikeyang1030-maker/spliceback/4b3b8cfe2ad7ae694b9aee335c6399e0f36d11fc/docs/reframe-zh.png)](https://spikeyang1030-maker.github.io/spliceback/wide/?reframe=1#zh)

[**有 140 帧看起来像别处，真的剪错了吗？**](https://github.com/spikeyang1030-maker/spikeyang1030-maker/tree/main/notes/shot-order)　用近两分钟的成片做了一次实验。把 49 个镜头重新排列，在浏览器编码前核对全部 2,802 帧。附复现脚本。

[用自己的视频](https://spikeyang1030-maker.github.io/spliceback/local/#zh) · [离线版](https://spikeyang1030-maker.github.io/spliceback/local/SpliceBack-Local.zip) · [4K 逐帧测量](https://spikeyang1030-maker.github.io/spliceback/wide/uhd/#zh) · [取景原理](https://github.com/spikeyang1030-maker/spliceback/blob/main/docs/landscape.md#check-the-exported-pixels) · [中文说明](https://github.com/spikeyang1030-maker/spliceback/blob/main/README.zh-CN.md) · [English demo](https://spikeyang1030-maker.github.io/spliceback/start/#en)

### 已经在原点，为什么还要绕一圈？

假设从附近任何一点出发，都能在一分钟内回到原点。能否让控制方案随起点连续变化，并且从原点出发时始终使用零控制？ [**读图解 →**](https://github.com/spikeyang1030-maker/MathDiscovery/tree/main/stories/01-control)

**[001　Coron 猜想](https://github.com/spikeyang1030-maker/Coron-Conjecture)**　一个十二维候选反例，待独立审查。 [手稿 PDF](https://github.com/spikeyang1030-maker/Coron-Conjecture/blob/main/paper/main.pdf)

**[002　回路连通性](https://github.com/spikeyang1030-maker/Loop-Connectivity)**　连续选取的五个等价条件，已通过 Lean 4 本地检查。 [查看定理](https://github.com/spikeyang1030-maker/Loop-Connectivity/blob/main/Loops/Theorem.lean#L79-L95)

### 可以动手试的项目

**[两步能走到哪里？](https://github.com/spikeyang1030-maker/two-step-reachability)**　拖动目标点，试着用两次有限推力到达它。把两支箭头的长度都固定成 1，原来够得到的点可能就够不到了。[下载离线图解](https://github.com/spikeyang1030-maker/two-step-reachability/releases/download/v1.0.0/two-step-reachability.html)

**[wheelpair](https://github.com/spikeyang1030-maker/wheelpair)**　新版安装包里文件更多，为什么还会漏掉一个模块？这个命令行工具逐项比较 Python 安装包的文件和命令入口，首次发布也能检查。[复现三个真实案例](https://github.com/spikeyang1030-maker/wheelpair/blob/main/README.zh-CN.md)

### 已合并 · [Pygments #3667](https://github.com/pygments/pygments/pull/3667)

C 和 C++ 函数参数表里，`// ) int ignored` 是一整行注释。旧版遇到 `)` 就提前结束参数匹配，把里面的 `int` 当成了类型。这个补丁让分词器读完整条注释，并补上声明和定义的回归用例。

[上游合并记录](https://github.com/pygments/pygments/commit/41a571e86246721b565c4844ce93e3855f2c571b) · [原问题 #1139](https://github.com/pygments/pygments/issues/1139)　同一组 8 个本地复现用例在合并前通过 4 个，合并后全部通过。

### 其他上游投稿

| 项目 | 解决的问题 |
| --- | --- |
| [JSXGraph #984](https://github.com/jsxgraph/jsxgraph/pull/984) | 德语坐标轴把 1000 标成了 1。[看四个刻度例子和复现方法](https://github.com/spikeyang1030-maker/spikeyang1030-maker/tree/main/notes/axis-labels) |
| [python-markdown2 #813](https://github.com/trentm/python-markdown2/pull/813) | 只有表头的表格会跨过空行，吞掉下一张表格或带竖线的正文。 |
| [Lean doc-gen4 #459](https://github.com/leanprover/doc-gen4/pull/459) | 文档漏掉了 `protected`，读者难以看出哪些定理仍需带命名空间使用。 |
| [Lean doc-gen4 #460](https://github.com/leanprover/doc-gen4/pull/460) | 先后生成几个库的文档后，查询第一个库可能拿到最后一个库的页面清单。 |

SpliceBack、两步能走到哪里、wheelpair 和这些补丁的主要实现与测试由 OpenAI Codex 在账号所有者授权下完成。评审和合并状态见各项目的 PR 页面。
