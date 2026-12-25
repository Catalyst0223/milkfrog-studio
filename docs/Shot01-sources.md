# Shot01 · 实录音源与使用说明

这组混音使用 Freesound 标记为 [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/) 的公开录音。使用站点可访问的高质量 MP3 试听版，源文件有损。下列 WAV 是 48 kHz、24 位立体声后期母带和分轨。它们不等同于原始无损录音。

| 实录来源 | 作者 | 用途 |
| --- | --- | --- |
| [荷兰空军双 F-16 飞越](https://freesound.org/people/Rudmer_Rotteveel/sounds/343746/) | Rudmer_Rotteveel | 航空底声、麦克风风压、低频 |
| [F-15 Launch](https://freesound.org/people/qubodup/sounds/187708/) | qubodup | 过镜喷气层与尾音 |
| [Idle F-22 Jet Plane](https://freesound.org/people/qubodup/sounds/187734/) | qubodup | 座舱环境 |
| [Jet Plane Flyby](https://freesound.org/people/qubodup/sounds/189446/) | qubodup | 奶蛙过镜与双机掠过 |
| [WhiteFox 键盘](https://freesound.org/people/grcekh/sounds/546166/) | grcekh | 开场逐字敲击 |
| [扩音器开关](https://freesound.org/people/cookies+policy/sounds/556358/) | cookies+policy | 发话键与最后一帧机械瞬态 |
| [扩音器静噪](https://freesound.org/people/cookies+policy/sounds/556361/) | cookies+policy | 无线电通道底噪 |
| [电子计时器单次按键音](https://freesound.org/people/Rudmer_Rotteveel/sounds/536422/) | Rudmer_Rotteveel | 红外搜索与锁定的声音设计 |

## V10.5 回放与分轨

九条 WAV 与总混统一从 F001 开始，24 fps，每帧 2000 个采样，每声道 356000 个采样。导入后保持原始声像、电平，单独播放总混或把九条分轨相加。MP4 内含 AAC 参考声。精确剪辑以 WAV 及 CSV 为准。

- Stem_Frog_Pass 叠合双 F-16、Jet Plane Flyby 和 F-15。F015 渐近，F017 低频进入，F023 为清晰主掠过。
- Stem_Jets_Flyby 含 F042 和 F046 双机掠过、交叉声像和加力尾音。
- Stem_Pressure 叠加录音中的低频和风压。Stem_Wing_Wind 在 F071 提前渐入，F076 进入翼尖。Stem_Air_Bed 为开场和座舱环境。
- Stem_Title_SFX 单独保留真实键盘声。Stem_Radio 是按键和底噪，不含英语对白。Stem_Release 在 F178 使用实录开关与喷气风压瞬态，衔接下一镜。
- Stem_HUD_Lock 从 F135 开始，较 F140 画切提前 5 帧。十次短音递进，F164–177 为持续长音。使用实录提示音降调、剪辑和循环延长。它是模拟座舱告警的声音设计，未使用真实 F-22 告警录音。

所有声音均以 FFmpeg 对实录做剪辑、变速、频段、立体声与动态处理。无合成白噪声、程序生成的喷气声或 AI 旁白。
