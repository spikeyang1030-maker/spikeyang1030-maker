<a href="https://github.com/spikeyang1030-maker/MathDiscovery">
  <picture>
    <source media="(max-width: 600px)" srcset="./orbit-small.png">
    <img width="100%" src="./orbit.png" alt="杨逸飞 · Yifei Yang — MathDiscovery · Control theory and AI-assisted mathematics">
  </picture>
</a>

我在 [**MathDiscovery**](https://github.com/spikeyang1030-maker/MathDiscovery) 记录用 AI 探索数学难题的过程。我负责选题和研究指导，ChatGPT 和 Codex 完成主要推导、写作与形式化。

### 剪辑工程丢了，能从成片剪回去吗？

**[SpliceBack](https://github.com/spikeyang1030-maker/spliceback)**　手里只剩低清成片和一堆原视频，怎么重新交一版高清的？这个工具在本地浏览器里查找镜头来源和起始帧，重建一条可以继续修剪的时间线。

[**拖动分界线看上海夜景 →**](https://spikeyang1030-maker.github.io/spliceback/restore/)　左边是 360p 成片，右边是找回原素材后用 Shotcut 的渲染引擎重新输出的同一帧。手机也能试。

[![拖动对比上海夜景的低清成片和原素材重渲染画面](./restore.png)](https://spikeyang1030-maker.github.io/spliceback/restore/)

固定算法后，用同一组 9 段实拍素材重新剪了一条 3 分钟的片子。72 个镜头里，720p 版有 63 个完整找回原文件、起始帧和两端剪点，360p 版有 42 个。重复运动和低清画面仍需人工检查。[逐帧测试与局限](https://github.com/spikeyang1030-maker/spliceback/blob/main/docs/long-edit.md)

[也可以看一段改剪前后的对比](https://spikeyang1030-maker.github.io/spliceback/recut/)。在电脑上[打开工具](https://spikeyang1030-maker.github.io/spliceback/)，选 05 号镜头，点击「查看入点前画面」，就能看到被剪掉的两秒。

**播客剪好了，视频还得再剪一遍吗？** 在[声音反剪实验版](https://spikeyang1030-maker.github.io/spliceback/audio/)里播放 6.75 秒的 MP3，点第 02 段，看它如何从十秒原片中找回湖边的画面。示例用的是音乐。另有[三段中英文朗读的实测和误差](https://github.com/spikeyang1030-maker/spliceback/blob/main/docs/voice-tests.md)。

[中文使用说明](https://github.com/spikeyang1030-maker/spliceback/blob/main/README.zh-CN.md) · [下载示例工程](https://github.com/spikeyang1030-maker/spliceback/releases/latest/download/SpliceBack-example.zip) · [实拍画面来源与署名](https://github.com/spikeyang1030-maker/spliceback/blob/main/docs/long-edit.md#inspect-the-restored-frames)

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
