# 两项只读检查

从本 Skill 根目录运行。输入文件只读。不要对来历不明的工程开启自动执行。示例文件名替换为实际路径。若上游已提供专门的预检或锁定清单，继续执行原有检查。这两项用于补查。

## 看时码和 WAV 是否对齐

[check_timing.py](../scripts/check_timing.py) 使用 Python 3 标准库。首末帧均含，首帧默认 1，24 fps、48 kHz。可单独查时码，不需提供 WAV。用工程实际的混音起算帧。脚本只接受整数帧率和每帧整数采样。短码 SS:FF 里的 SS 是总秒数，也接受 HH:MM:SS:FF。出点不能作为可见帧传给 --at。

```sh
python3 scripts/check_timing.py --last 516 --cues assets/starbase-cues.csv --at 01:00 02:15 04:10 07:05 11:18 12:06 15:17 18:15
python3 scripts/check_timing.py --first 169 --last 582 --cues AudioCues.csv --wav Master-Mix.wav --at 00:10
```

- --wav 校验 PCM WAV 的采样率、每声道样本总数及可读取的数据字节数。请提供对应完整区间的音轨。声道数量和位深在输出中列出。压缩音频、浮点 WAV 和带编码延时的影片请另行解码检查。
- --cues 支持两套 UTF-8 CSV 表头，可带 BOM。两者均为 24 fps 与 48 kHz。事件表参考[回收片原表](../assets/starbase-cues.csv)，事件名“出点”可用末帧加一。区间表必需列为 工程首帧、工程末帧含、预览首帧从1起、预览末帧含、预览入点24fps、预览出点不含、起采样48kHz、止采样不含。不同轨允许重叠。
- 报错显示行号和错位字段。工具检查行内换算，无法证明未遗漏事件、表演与声音一致、混音包含指定轨道或所有事件没有一起被挪动。锁版另核文件哈希，解码并人工试听。

## 查动作与相机是否被改过

[scene_signature.py](../scripts/scene_signature.py) 用 Blender 5.3 自带 Python 和 NumPy。在两个独立后台进程中用同一 Blender 版本、相同场景和相同采样帧运行。文件路径用绝对路径最稳妥。将 blender 换成本机可执行文件。以下假设当前目录可写，--out 需指向尚不存在的新文件，建议放在项目审查目录。省略 --out 时仅打印摘要。不会保存工程、渲染图片或改写锁定清单。

```sh
blender -b --factory-startup --disable-autoexec "Approved.blend" --python-exit-code 1 -P scripts/scene_signature.py -- --probe 25 64 107 174 283 295 378 448 --out "before.json"
blender -b --factory-startup --disable-autoexec "Candidate.blend" --python-exit-code 1 -P scripts/scene_signature.py -- --probe 25 64 107 174 283 295 378 448 --baseline "before.json"
```

- 比较全部动作中的关键帧曲线、点坐标、左右手柄、主要插值信息，另查当前场景的帧范围、帧率、时间标记、相机数据关联、顶层音频条的主要属性及音源内容。--probe 逐点读取当前活动相机的求值世界矩阵、焦距、位移和正交缩放，取六位小数。无活动相机时为 null，应另查场景设置。
- 两次必须传一致的帧号。比较不一致会返回非零并提示差异类别。输出前五个统计和摘要兼容原回收片的算法。--baseline 需要本工具输出的 JSON 对象，不能直接传原包的数组格式 lock.json。
- 新增灯光动画、重命名动作或更改无关动作也会触发差异。把变动逐项与授权清单核对，禁止盲目重置基线。该工具不覆盖所有驱动、动作分配、NLA、修改器、形态实际结果、渲染裁切、对焦、材质、外部后期、声音偏移或隐藏在嵌套条中的音频。使用自动执行受限的工程时需查看加载警告，不能以两次都未求值的结果证明一致。
- 对照相机摘要后仍需核对实际投影、运动、最终画面和声音。制作脚本若在渲染时才施加效果，必须另查脚本入口。跨 Blender 大版本先复测接口。

## 已做的边界测试

原片 516 帧、27 个事件和单声道 WAV，另一部 414 帧、62 个区间和立体声 WAV 都按源文件检查过。在一份临时表里把第一次喷粉的时码推后一帧，工具报第 6 行。V2.7 Look 与 V2.8 两个原工程八个机位点和曲线摘要匹配。在临时摘要中只改 F283 的焦距值，比较器只报该帧。这里记录的是工具测试范围，不构成下一部作品的验收。
