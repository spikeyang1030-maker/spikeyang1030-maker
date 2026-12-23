<a href="https://github.com/spikeyang1030-maker/MathDiscovery">
  <picture>
    <source media="(max-width: 600px)" srcset="./orbit-small.png">
    <img width="100%" src="./orbit.png" alt="杨逸飞 · Yifei Yang — MathDiscovery · Control theory and AI-assisted mathematics">
  </picture>
</a>

我在 [**MathDiscovery**](https://github.com/spikeyang1030-maker/MathDiscovery) 记录用 AI 探索数学难题的过程。我负责选题和研究指导，ChatGPT 和 Codex 完成主要推导、写作与形式化。

### 剪辑工程丢了，能把剪掉的两秒加回来吗？

[**SpliceBack**](https://github.com/spikeyang1030-maker/spliceback) 从成片出发，在原素材里寻找每个镜头的起始帧。找到后，可以把剪掉的画面加回来。整个过程在本机浏览器里完成。

[**18 秒演示**](https://spikeyang1030-maker.github.io/spliceback/clips/#zh) · [**开声对比两版 →**](https://spikeyang1030-maker.github.io/spliceback/recut/)　同一辆车经过同一座桥。第二遍早两秒开始，多了两声喇叭。画面和声音都来自同一份原片，示例音效由程序合成。

[**亲手改剪 →**](https://spikeyang1030-maker.github.io/spliceback/cut/sound/)　点扬声器，再点「加回两秒」。浏览器支持 AAC 编码时，点「生成原声 MP4」就能保存 12 秒的成片。还可以导出带同期声的 Shotcut 工程。也可以[用雁群过马路的实拍画面试一次](https://spikeyang1030-maker.github.io/spliceback/cut/camera/)，从 360p 预览和高清原片剪出 720p 静音成片。

<a href="https://spikeyang1030-maker.github.io/spliceback/cut/sound/">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="./spliceback-cut.png">
    <img alt="在原片中找到小车驶上桥的镜头，把起点提前 48 帧，再导出十二秒的短片" src="./spliceback-tour.gif" width="960">
  </picture>
</a>

三分钟实拍测试里，72 个镜头中，720p 版有 63 个完整找回原文件、起始帧和两端剪点，360p 版有 42 个。重复动作仍需人工检查。[实测和局限](https://github.com/spikeyang1030-maker/spliceback/blob/main/docs/long-edit.md) · [演示复现与素材署名](https://github.com/spikeyang1030-maker/spliceback/blob/main/docs/cut.md)

[中文说明](https://github.com/spikeyang1030-maker/spliceback/blob/main/README.zh-CN.md) · [手机对比上海夜景](https://spikeyang1030-maker.github.io/spliceback/restore/) · [按成品音频剪视频](https://spikeyang1030-maker.github.io/spliceback/audio/)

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
