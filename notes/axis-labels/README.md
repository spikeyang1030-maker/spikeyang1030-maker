# 一千，怎么变成了 1？

用 JSXGraph 画一条横轴，每隔 1000 标一次数。把显示语言设为德语，你会看到这样的刻度。

| 横坐标 | 1000 | 2000 | 3000 |
| --- | ---: | ---: | ---: |
| 原程序 | 1 | 2 | 3 |
| 应当显示 | 1.000 | 2.000 | 3.000 |

图上三个点都在正确的位置。**刻度文字把读数缩小了一千倍。**

[上游补丁与讨论](https://github.com/jsxgraph/jsxgraph/pull/984) · [代码和测试](https://github.com/jsxgraph/jsxgraph/pull/984/files) · [离线对照页](demo.html)（在文件页选择 Download raw file，保存后用浏览器打开）

## 哪一步丢了三个零？

德语数字里的点可以用来分隔千位。浏览器执行 `Intl.NumberFormat("de-DE").format(1000)`，得到的就是 `1.000`。接下来，[刻度格式化函数](https://github.com/jsxgraph/jsxgraph/blob/06a3b4d1c7e86277192bb04383b451233a094fa9/src/base/ticks.js#L1327-L1356) 又尝试精简小数，先删末尾的零，再删末尾的点，最后只剩下 `1`。

同一段代码还会改坏另外三种文字。

| 显示要求 | 原程序 | 补丁版 |
| --- | --- | --- |
| 英语科学计数法，一百二十亿 | `1.2E1` | `1.2E10` |
| 英语单位，2 米，开启指数美化 | `2•10ters` | `2 meters` |
| 英语数字，最少保留两位小数 | `1.2` | `1.20` |

第二行的原因很有意思。指数美化程序看见 `meters` 里的第一个 `e`，把它当成了科学计数法的指数标记。

补丁让本地化后的数字沿用浏览器给出的字符串，跳过小数精简和指数美化。JSXGraph 仍然处理比例符号和 Unicode 负号。普通数字与分数沿用原来的显示规则。

## 自己复现

在加载了 JSXGraph 的网页中放一个宽 640 像素、高 320 像素、ID 为 `jxgbox` 的空容器，然后运行下面的脚本。

```js
const board = JXG.JSXGraph.initBoard("jxgbox", {
    axis: true,
    boundingbox: [-100, 5, 3100, -5],
    intl: { enabled: true, locale: "de-DE" },
    defaultAxes: {
        x: { ticks: { insertTicks: false, ticksDistance: 1000, minorTicks: 0 } }
    }
});
const ticks = board.defaultAxes.x.ticks[0];
console.log(ticks.labels.map(label => label.plaintext));
```

在 Chrome 中，用[原版代码](https://github.com/jsxgraph/jsxgraph/tree/06a3b4d1c7e86277192bb04383b451233a094fa9)构建后读到 `["1", "2", "3"]`。换成[补丁版](https://github.com/spikeyang1030-maker/jsxgraph/tree/4fc396b6b1ef6ebaacfef9c8a20038f0211449d6)，同一个例子得到 `["1.000", "2.000", "3.000"]`。

在本地 Windows 的 Chrome Headless 上，两组新增回归测试在原版均失败，补丁版通过全部 703 项测试。离线示意图使用两版刻度函数的实际输出。代码、验证与本文由 OpenAI Codex 在账号所有者授权下完成，是否采纳以[上游记录](https://github.com/jsxgraph/jsxgraph/pull/984)为准。
