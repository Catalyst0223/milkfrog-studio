# 从第一帧到一条新片

原创与已有剧本见[编导协作流程](skills/milkfrog-cinema/references/director-workflow.md)。有原片的仿拍先看[Roadster 2 发布会案例](skills/milkfrog-cinema/references/ramp-review.md)。已确定拍什么，再用本页操作 Blender。

第一次只需要 Blender 5.3、START.cmd 和 04-MilkFrog-Studio.zip。无需下载全部成片。建议在本地短路径工作，例如 D:\\MilkFrog。所有练习先另存副本。只打开你信任的文件，练习工程不要求开启脚本自动运行。

## 01　跑通最小示例

把 04 解压到 START.cmd 旁，检查目录只有一层 Studio。布局如下。其余工程用到再解压。

```text
MilkFrog/
  START.cmd
  Studio/
    Blank.blend   Hero.blend   Practice.blend   Cameras.blend
    Ocean.blend   Clouds.blend   Ignition.blend   Exhaust.blend
    cache/
  01-Starbase-V28/
  02-NYC-Shot01/
  03-NYC-Shot02-R6/
  03-NYC-Shot02-Fix4/
  03-NYC-Shot02-Fix5/
  03-NYC-Shot02-Fix6/
  R20/
  R22/
```

在 Windows 双击 START.cmd，按 1 渲染第 12 帧。检查新建 Preview 文件夹中的 Practice-0012.png。按 2 渲染 F1–26。其他系统打开 Studio/Practice.blend，先按 F12，再用 Render → Render Animation。默认写入工程旁 Output，开跑前改到自己的空目录。用 24 fps 看一遍，手肘从弯到伸、双膝交错、胸口带着转，角色留在摄影棚里。这个短练习无声，专门看关节。想听完整混音，使用 Tide。

## 02　搭建自己的镜头

1. 打开 Blank.blend 并另存为 MyShot.blend。模板是 1080×1920、24 fps、72 帧的空摄影棚，内含 70 mm 相机和两盏灯。用数字键盘 0 看取景。若看不见骨架或参考线，用 Shift+Alt+Z 或视图右上角的双圆图标打开叠加显示。
2. 选择 File → Append，进入 Hero.blend → Collection → V28 Character。用 Append 得到本地可改的角色。若需要全部动作列表，最省事的是直接从 Hero.blend 另存。也可以在 Append → Action 中按下表追加。
3. 选中 Tripo pose rig，在 Dope Sheet 的 Action Editor 选择动作。若显示槽位，选同名骨架槽。骨骼为 41 根。按空格播放，一次只试一段。为避免上一段未打键的关节残留，先解除原动作，在 Pose Mode 全选后 Alt+G、Alt+R、Alt+S 清变换，再绑定新动作。
4. 另建一个 Empty 放在角色中心，选骨架，最后选 Empty，Ctrl+P 选 Object (Keep Transform)。用 Empty 控制整条飞行路线，用骨架做发力。这样换动作不会覆盖飞行路径。这里的局部动作不携带灭火器、车把、握把约束或世界位移。角色按两米高度摆入摄影棚，导入实景时先核标尺。
5. 切换到 painted skin 的绿色三角图标，展开 Shape Keys。试调 Cheeks • buffeting、Mouth • compression、Eye • smile，悬停 Value 按 I 记录，再隔 4 帧归零并打键。控制表情时保持横嘴和光滑面部。V28-Expressions 是形态键动作，绑定在 Key 数据上。V28-FaceMaterial 对应材质节点树，保留原 516 帧。它们都不应赋给骨架。也可在 Shader Editor 给 Value、Value.001、Value.002 分别打键，先复制材质，避免影响同场其他角色。

|动作|原片帧|用途|
|---|---|---|
|V28-Spray|90–115|抱瓶与喷粉反应|
|V28-Panic|116–135|急拍|
|V28-Throw|136–161|侧拉和甩瓶|
|V28-Misfire|162–195|失败与反应|
|V28-Thrust|196–239|蓄力与反推|
|Tide-Reach|648–662|中速捞手|
|Tide-Spin|690–715|高速乱划|
|Tide-Dive|767–793|俯冲局部姿态|
|Tide-Skim|834–868|贴水局部姿态|

动作从 F1 重新计时，保留逐帧采样，帧间使用自动夹紧曲线。要修改原始切线或找回道具接触关系，请打开 01 或 R22。形态键片段取 V28 F90–195。角色库去掉了原塔架和支撑接触专用的几何修正，近景仍要检查腋下、肘腹与大腿。

## 03　亲手剪一条三秒动作

先搭一个便于看清的静机位。用 NLA Editor 在同一轨道 Add → Action Strip 依次放入 Tide-Reach、Tide-Spin 和 Tide-Dive。将每段 Repeat 设为 1，分别从 F1、F18、F46 开始，末段落到 F72。选中相邻两段，用 Add → Transition 填满间隔。把区间设为 F1–72，先看肩膀会不会突然换边。若有硬折，拉长过渡并相应缩短前一段。

在 Empty 上分别于 F1、F18、F43、F72 给位置和旋转打键。先左右偏移 0、0.06、−0.08、0 米，再让身体侧倾从 0° 到 12° 再到 25°，末段沿前进方向转入俯冲。位置用 Bézier，避免中途停死。先看静音轮廓。若手遮脸，改肩肘和甩动平面，保留头部的阅读时间。这个示例只演练角色局部表演，整段俯冲方向还要由 Empty 对准实际轨迹。

## 04　把拍摄环境接进来

每个效果都可以独立打开。第一次保留原帧号和相机按 F12。缓存必须和工程同级。若要复用，File → Append → Collection，选择 FX 开头的集合。需要原运镜时同时追加 Camera 集合，选相机并用 Ctrl+数字键盘 0 设为活动相机。世界光不会随集合自动导入，可在 World 中追加或直接从该效果工程另存。

|文件|试帧|观察与动手项|
|---|---|---|
|Cameras|583、650、850|三台原片机位，切点 583、634、744。空场中只保留运镜。新场景先按实际尺寸移动目标或整组机位|
|Clouds|690 附近连看 12 帧|高速前景与远景云缕。先调整密度再改形状，一帧只有薄雾时前后拖动|
|Ignition|796、812|查看爆燃、补光与余烟。调发光衰减前先看烟的位移|
|Exhaust|850、890|喷口、体积尾迹、音爆。保留相对滑落，避免把整列尾烟焊在喷口|
|Ocean|850、862|双层实时海浪、云影、水滴和白沫。保持 Ocean 未烘焙，降低试渲分辨率后再试渲|

这些是原片空间中的分层工程。海面保留原航迹坐标，云会擦过镜头，爆燃没有雕像，尾焰没有角色。使用同一段落时保留共用世界坐标。将全部物件单独归零会破坏相对位置。迁移到全新路线要重设航迹、喷口和云层的相对位置，并核对 VDB 的帧起点。先从 R22 成片工程看齐全效果，再对照独立层调整。缓存缺失时用 File → External Data → Report Missing Files，并恢复配套目录，禁止把不同版本的同名 VDB 混起来。

## 05　声音、渲染与交付

- 在 R22 用 F583 作起点。24 fps 下每帧占 2,000 个 48 kHz 样本，F888 对应第 610,000 个样本偏移。全片 361 帧，每声道 722,000 个样本。八轨与总混任选一套，叠放会翻倍。用 [检查工具说明](skills/milkfrog-cinema/references/checks.md) 核对自制 WAV。
- Windows 入口 3 跑 V28，4 跑第一镜 PNG，5 跑第二镜 R6，6 跑循环海报，7 跑 Tide 全片，8 跑 Tide 五个检查帧，9 只做 Tide 预检。A、B、C 分别启动 Fix4、5、6。大型任务交给原版启动器，显卡、FFmpeg、原始文件校验要求仍然有效。详见 [工程目录](PROJECTS.md)。首次使用先按 9，再按 8，确认显存和空间后才按 7。
- 渲染自己的改版时，另存并使用个人输出目录。原包校验失败时重新解压原件，自制改版从 Blender 渲染，不要强行通过原包校验。先出 PNG 序列，对首尾帧、切镜、动作峰值逐一复查，再在剪辑软件中按 24 fps 导入序列、对齐 WAV 并导出视频。
- 找不到 Blender 时，确认安装 Blender 5.3，或把 BLENDER_EXE 环境变量设为 blender.exe 的绝对路径。只有 Mac 时可直接用 Blender 开工程。Windows 专用合成和 OptiX 入口需要对应环境。
