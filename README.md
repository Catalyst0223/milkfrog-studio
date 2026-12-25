# MilkFrog Studio 1.0 · 奶蛙电影工坊

## 想拍出自己的第一条奶蛙短片，先看这里

[从点子到审片 · Gemini 与 Codex 怎么配合](skills/milkfrog-cinema/references/director-workflow.md) ｜ [Roadster 2 发布会仿拍对照](skills/milkfrog-cinema/references/ramp-review.md) ｜ [首轮自审十问](skills/milkfrog-cinema/references/first-cut.md)

先说明是原创、已有剧本，还是对照原片仿拍。原创时和 Gemini 一起找笑点。有参考片时先拆镜，标出哪些要还原，哪些可以改编。

> 请用 $milkfrog-cinema，在我的分镜上完成一轮预演、回看和修正。仿拍先对照原片的构图与节拍，已有剧本沿用定稿。用成片机位看清受力、反应和惯性，关掉烟和声音再看一次，修最影响导演意图的两处后再交小样。保留我明确锁定的内容。

**从 RC1 升级**　旧发布附件里的 Skill 保留原版。请从 [main](https://github.com/Catalyst0223/milkfrog-studio/tree/main/skills/milkfrog-cinema) 取整个 skills/milkfrog-cinema 目录，备份同名旧版再更新。无需重下大型工程。可让 Codex 复述 first-cut.md 的落地检查，确认读到了新文件。

从角色练习开始，逐步拆解回收、纽约空战、海面冲刺和循环海报。当前为作者审阅版。文件准备和发布授权分别记录。

**第一次打开**　下载 04-MilkFrog-Studio.zip 并完整解压。把仓库的 [START.cmd](START.cmd) 放在 Studio 文件夹旁。Windows 按 1 试渲，按 2 渲染 26 帧。macOS 在 Blender 5.3 中打开 Studio/Practice.blend，定位 F12 后按 F12 键。

[从零开始的制作教程](GUIDE.md) · [整片工程与补丁顺序](PROJECTS.md) · [素材来源与权限清单](RIGHTS.md) · [导演手册](skills/milkfrog-cinema/SKILL.md)

|阶段|交付内容|位置|
|---|---|---|
|v0.1|导演工作流、镜头卡、实战复盘、时码和动画检查|skills 目录与 00|
|v0.2|V28 角色、41 骨绑定、形态键与材质表情、9 段局部动作|04 的 Hero、Practice|
|v0.3|海面、穿云、爆燃、尾焰、三机位运镜|04 的 Ocean、Clouds、Ignition、Exhaust、Cameras|
|v1.0|空白摄影棚、可渲练习、8 份原工程、统一 Windows 入口、分步教程|04 的 Blank、Practice 及各工程附件|

## 试渲参考

![独立角色练习第十二帧](docs/Practice-0012.png)

这张图来自练习工程。特效分层试渲见 [操作教程](GUIDE.md)。复现完整布光、角色接触和声音请使用各片的整包。旧工程和补丁有各自的依赖，放在不同目录。

## 先做一条三秒钟的戏

1. 准备一个自己有权使用、已绑定的三维角色和一件道具。用 [镜头工作单](skills/milkfrog-cinema/assets/shot-card.md) 记录起始姿态、笑点和不能改的部分。
2. 将 skills/milkfrog-cinema 整个文件夹放进 Codex 的个人 skills 目录，已有同名版本时先备份。也可以直接让助手读 [SKILL.md](skills/milkfrog-cinema/SKILL.md) 和其中相关手册。
3. 把下面这段连同你的工程路径交给助手。第一次只看静音动作，过关后再给角色加材质、体积和声音。

> 用 $milkfrog-cinema 先只读检查角色、骨骼和道具，另存练习工程。做 24 fps、F1–72 的竖屏长焦跟拍。角色下坠时发现手里的伞只剩把手。F1–12 先看道具，F13–19 拉向外侧甩掉，别扫过脸。F20–36 用约 8 帧一圈捞空气。F37–56 加速到约 4.5 帧一圈，肘膝有屈伸，手腕晚 1–2 帧。F57–66 看到下方目标，动作逐渐刹住，眼睛和头先动，胸口跟上。最后六帧留给观众看懂。身体保留翻滚惯性。先出 360×640 白模和 F16、F28、F48、F63 四帧。报告道具穿模、脸部可读性和两段手速差，等我审后再做灯光。

## 遇到问题时

- 角色像在慢泳，先看 [表演与摄影](skills/milkfrog-cinema/references/craft.md) 和 [Tide 复盘](skills/milkfrog-cinema/references/tide.md)。
- 笑点看不懂，读 [导演方法](skills/milkfrog-cinema/references/direction.md) 和 [回收片取舍](skills/milkfrog-cinema/references/starbase.md)。
- 每次返修都会改坏别处，使用 [返修流程](skills/milkfrog-cinema/references/review.md) 和 [两个只读工具](skills/milkfrog-cinema/references/checks.md)。
- 要跨机渲染，读 [声音与交付](skills/milkfrog-cinema/references/delivery.md)。

## 授权状态

作者确认，本项目中所有使用 Tripo 制作的模型均由作者本人制作，已同意随工程上传 GitHub。公众修改、商用和再分发的许可范围另行说明。文中涉及的第三方品牌、影片和素材不随本仓库授权。

## 工程下载

见 [完整工程目录与复现步骤](PROJECTS.md)。本页的三秒练习无需下载全部工程。

## 已跑通的示例

[26 帧无声练习视频](docs/Practice.mp4) 来自 Blender 5.3 的 Cycles 实渲。下表为不同图层各自打开后的低采样检查，供排查机位、材质和依赖。

|云缕 F690|点火 F796|尾焰 F850|海面 F850|
|---|---|---|---|
|![云](docs/Clouds-check.png)|![火](docs/Ignition-check.png)|![尾焰](docs/Exhaust-check.png)|![海面](docs/Ocean-check.png)|
