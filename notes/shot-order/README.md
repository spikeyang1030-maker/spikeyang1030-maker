# 剪对了，为什么有 140 帧看起来像别处？

[**动手把雁群移到开头**](https://spikeyang1030-maker.github.io/spliceback/split/?order=1#zh) · [项目源码](https://github.com/spikeyang1030-maker/spliceback/tree/2836a415ea9d48e35c165fc968700f95a4ef361f) · [Browser check](capture.mjs) · [Independent check](verify.py)

把一条成片拆成 49 个镜头，先把最后一个移到开头，再把原来的第 24 个移到最前面。结果应当从 24、49、1、2 开始。怎样检查剪辑器有没有偷偷多留或少留一帧？

在 [SpliceBack](https://github.com/spikeyang1030-maker/spliceback) 的这次测试里，视频长 116.75 秒，每秒 24 帧，共 2,802 帧。剪辑时只把这一条静音 MP4 交给浏览器。验收脚本另存有剪点清单。

## 先看下载的视频

对输出的每一帧，取 1,590 个灰度采样点。和输入成片的每一帧比较，平方差之和最小的排在第一。只看这个结果，似乎有 140 帧剪错了。

有两件事会干扰判断。测试片反复使用了相同的拍摄素材，有时同一瞬间在片里出现多次。烛光等镜头的相邻画面又很相似。H.264 重新压缩后，采样距离的第一名可能发生变化。需要检查的还有帧送进编码器时的内容。

## 在压缩前再查一次

1. 正常运行一次，保存剪辑表和视频。用原始测试清单独立计算新顺序，核对 49 行的时间线区间和源区间。
2. 第二次运行时，测试脚本在浏览器的本地渲染线程中记录传给 `VideoEncoder.encode` 的画面。只读取副本，原帧照常交给编码器。发布的编辑器没有这段记录代码。
3. 使用 PyAV 顺序解码输入成片，按相同的 NV12 排列，用全部亮度和色度字节计算每一帧的 SHA-256。源片的 2,802 个指纹互不相同。按预期顺序逐个比较指纹和时间戳。
4. 比较两次输出的压缩视频包和显示时间戳。这样能检查记录动作是否影响了这两次的编码结果。这里不要求 MP4 容器的元数据相同。

| 在本机实测的项目 | Chrome 159 | Edge 159 |
| --- | ---: | ---: |
| 正确的剪点 | 48 / 48 | 48 / 48 |
| 正确的剪辑表区间 | 49 / 49 | 49 / 49 |
| 解码后，预期画面在采样距离上排名第一（含并列） | 2,662 | 2,662 |
| 编码前，画面指纹或时间戳不符 | 0 | 0 |
| 两次运行相同的视频包及显示时间戳 | 2,802 / 2,802 | 2,802 / 2,802 |

**结论**　这组测试中，送到编码器的 2,802 幅画面都在正确的位置。重排后的 MP4 是有损视频。采样相似度适合筛查可疑位置，不能单独证明错帧。这里的结论只覆盖这一份素材、这次移动和所测机器，不能外推到任意视频或浏览器。

## 复现

从 [SpliceBack 的这次提交](https://github.com/spikeyang1030-maker/spliceback/tree/2836a415ea9d48e35c165fc968700f95a4ef361f) 的工作目录运行。需要桌面 Chrome、Node 24 和 Python，建议使用独立虚拟环境。把本目录的 `verify.py` 和 `capture.mjs` 一起放进工作目录下的 `.cache/shot-order/`。下面的环境准备会下载依赖和九份公开录像。浏览器测试本身断网运行，不读取个人素材。

```sh
npm ci --ignore-scripts
npm run build -- --local-only
python -m pip install av==19.1.0 Pillow==13.0.0 numpy==2.5.5 imageio-ffmpeg==0.8.2
python scripts/field/long_edit.py --seed 431652 --output .cache/solo-independent
python .cache/shot-order/verify.py
```

切换到 Edge 时先把环境变量 `TEST_BROWSER` 设为 `msedge`。若已有九条原始录像的缓存，可给 `long_edit.py` 加上 `--offline`。脚本从生成的 720p 文件复制前 49 个镜头，未重新压缩。浏览器下载和帧指纹只保留在临时目录，退出时清理。

本机使用 Windows、Node 24.24.0、Python 3.14.5，输入 MP4 的 SHA-256 为 `718235e5e57fcbf3dee5c74e66dc592f294290cd70ae7b668b525d6602a62937`。不同编码器、驱动或像素布局可能改变结果。脚本只检查紧密排列的 1280 × 720 NV12 或 I420。两次运行的视频包不同时，原始画面检查只适用于第二次运行。

项目由账号所有者发起，OpenAI Codex 负责主要开发和这项实验。这里的两个测试脚本使用 [MIT 许可](LICENSE)。示例录像的许可和来源见[项目说明](https://github.com/spikeyang1030-maker/spliceback/blob/2836a415ea9d48e35c165fc968700f95a4ef361f/docs/long-edit.md)。
