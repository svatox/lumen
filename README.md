![Lumen 图标](docs/images/icon-128.png)

# Lumen · 流明

一款 PotPlayer 风格的 Linux 媒体播放器。把视频拖进来，加载字幕，不用再操心解码器。

**简体中文** | [English](README.en.md)

[![许可：GPL-3.0-or-later](https://img.shields.io/badge/license-GPL--3.0--or--later-blue)](LICENSE) ![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue) ![Linux、Wayland 与 X11](https://img.shields.io/badge/platform-Linux%20(Wayland%20%26%20X11)-lightgrey)

![Lumen 中文界面：正在播放视频，显示中文字幕和播放列表](docs/images/screenshot-zh.png)

Lumen 把很多人离开 Windows 之后一直想念的播放器带回了 Linux：紧凑的暗色窗口、熟悉的鼠标习惯
（单击暂停、双击全屏、滚轮调音量、拖动移动窗口）、包含全部功能的右键菜单，以及你手指已经记住的
快捷键。播放由 [libmpv](https://mpv.io) 完成，所以它能播放 mpv 能播的一切，并带有硬件解码和正确
的字幕渲染；窗口和控件使用 Qt 6 绘制。

Lumen（流明）是 Ali Milani 的 [Samovar Lite](https://github.com/AliMilani/samovar-lite) 改名后的
简体中文本地化分支。原项目及其代码、文档均出自 Ali Milani；本分支增加了简体中文界面（并以中文
README 为主）、新名字和新图标。英文界面见 [README.en.md](README.en.md)。

## 特性

- **拖放即播。** 把文件、文件夹或 URL 拖到窗口上即可播放；播放中把字幕拖到视频上即可加载。
  按住 Ctrl 拖动，或拖到播放列表上，则加入队列。
- **字幕省心。** 视频旁边的同名字幕会自动加载。UTF-8 按 UTF-8 读取，其他编码默认按 Windows-1256
  （阿拉伯语/波斯语）读取，可在菜单中切换。同步、大小和位置都有快捷键；还可以同时显示第二字幕。
- **English 与 简体中文 界面。** 默认跟随系统语言；可在 首选项 > 通用 > 界面语言 中切换。
  Qt 自带的文件对话框和标准按钮也会翻译。
- **熟悉的操作。** 约一百个兼容 PotPlayer 的快捷键，在非拉丁键盘布局下也能用。
- **播放列表** 会自动把同一剧集的后续文件加入队列，支持循环和随机播放。
- **记住每个文件看到哪里。**
- **控制面板** 带 10 段均衡器、画面调节、字幕与速度滑块。
- **全屏也顺手**：控件、标题栏和播放列表在屏幕边缘出现；字幕会自动避开控件。
- 逐帧步进、A-B 循环、倍速、章节、缩放与平移、旋转、画面比例、截图到文件或剪贴板、音轨与字幕轨
  选择、音频输出选择。
- 原生支持 **Wayland** 和 **X11**；再次启动会把文件交给已经打开的窗口。

## 安装

Ubuntu / Debian：

```sh
git clone https://github.com/svatox/lumen.git
cd lumen
./install.sh
```

脚本会在项目目录里建立独立的 Python 环境，添加 `lumen` 命令和带“打开方式”支持的菜单项。
除缺少 libmpv 时会请求一次 `sudo` 外，不会在系统范围内安装任何东西。`./install.sh --remove`
可以卸载。

其他发行版：安装 Python 3.10+ 和 libmpv（包名可能是 `mpv-libs`、`libmpv` 或 `mpv`），然后运行
同一个脚本；或者用 `uv build`（或 `pipx run build`）构建 wheel，再用 `pipx install <wheel>` 安装。

安装 Lumen 会同时移除旧的 `samovar-lite` 命令、菜单项和图标。首次启动会读取 Samovar Lite 的配置
（`~/.config/samovar-lite/settings.json`）并保存到 `~/.config/lumen/`；旧文件保留不动。

## 使用

```sh
lumen                      # 空窗口：把文件拖进来
lumen movie.mkv            # 播放文件
lumen movie.mkv subs.srt   # 同时加载指定字幕
lumen ~/Videos/Show/       # 把文件夹加入队列
lumen https://...          # 播放 URL（YouTube 等站点需要 yt-dlp）
```

选项：`-f` 全屏，`--x11` 通过 XWayland 运行（启用窗口置顶），`--new` 打开第二个窗口，
`--verbose` 在终端打印引擎消息。

**视频上的鼠标操作：** 单击 = 播放/暂停，双击 = 全屏，拖动 = 移动窗口，滚轮 = 音量，中键 = 全屏，
右键 = 菜单，后退/前进键 = 上一个/下一个文件。全屏时，移到屏幕底边显示控件、顶边显示标题栏、
右边显示播放列表。

<details>
<summary><b>键盘快捷键</b></summary>

| 按键                                  | 功能                                                             |
| ------------------------------------- | ---------------------------------------------------------------- |
| Space                                 | 播放 / 暂停                                                      |
| Enter                                 | 全屏（Esc 退出）                                                 |
| Left / Right                          | 快退 / 快进 5 秒（Ctrl：30 秒，Shift：1 分钟，Ctrl+Alt：5 分钟） |
| Up / Down                             | 音量；M 静音                                                     |
| PgUp / PgDn                           | 上一个 / 下一个文件（Shift：章节）                               |
| Backspace                             | 从头播放                                                         |
| F / D                                 | 下一帧 / 上一帧                                                  |
| C / X / Z                             | 加速 / 减速 / 恢复正常速度                                       |
| G                                     | 跳转到指定时间                                                   |
| [ &nbsp; ] &nbsp; \                   | A-B 循环：起点、终点、清除                                       |
| , &nbsp; . &nbsp; /                   | 字幕同步 -0.5 秒 / +0.5 秒 / 重置                                |
| Shift+, &nbsp; Shift+. &nbsp; Shift+/ | 音频同步 -0.05 秒 / +0.05 秒 / 重置                              |
| Alt+O                                 | 加载字幕                                                         |
| Alt+H / Alt+L / L                     | 隐藏字幕 / 下一条字幕 / 字幕菜单                                 |
| A / Shift+A                           | 音轨菜单 / 下一条音轨                                            |
| Alt+PgUp, Alt+PgDn, Alt+Up, Alt+Down  | 字幕大小与位置                                                   |
| Ctrl+O, F3 / F2 / Ctrl+U              | 打开文件 / 文件夹 / URL                                          |
| F4                                    | 关闭当前播放                                                     |
| F5 / F6 / F7                          | 首选项 / 播放列表 / 控制面板                                     |
| Tab / Ctrl+F1                         | 播放信息浮层 / 完整信息窗口                                      |
| Ctrl+E, Ctrl+C                        | 保存 / 复制当前帧（Ctrl+Alt：带字幕）                            |
| 1 2 3 4                               | 窗口大小 50 / 100 / 150 / 200 %                                  |
| W E, R T, Y U, I O, Q                 | 亮度、对比度、饱和度、色相、重置                                 |
| Numpad 9 1 / 4 6 8 2 / 5              | 缩放 / 平移 / 重置                                               |
| Alt+K, Ctrl+Z, Ctrl+V                 | 旋转、水平翻转、垂直翻转                                         |
| Ctrl+T                                | 窗口置顶                                                         |
| Ctrl+Q, Alt+F4                        | 退出                                                             |

</details>

设置保存在 `~/.config/lumen/settings.json`。

## 限制

- **窗口置顶** 在原生 Wayland 下不可用。请用 `--x11` 启动，或在 首选项 > 通用 中开启。
- Wayland 下不会恢复窗口位置；窗口由合成器放置。
- 未实现：皮肤、滤镜管理、电视与采集设备、3D、书签，以及窗口未聚焦时的媒体键控制（MPRIS）。
- 已在 Ubuntu GNOME（Wayland 与 X11）上测试。其他桌面环境应该可用但测试较少；上游基础播放器的
  问题可以到 [上游 Samovar Lite](https://github.com/AliMilani/samovar-lite/issues) 反馈。

## 故障排查

- **硬件解码** 使用 copy-back 解码器，适用于各种 GPU 和会话类型。Intel / AMD 显卡会优先尝试
  VA-API。如果控制栏徽标显示 `S/W`，或笔记本播放视频时唤醒了 NVIDIA 独显，请安装 VA-API 驱动
  （Intel 上：`sudo apt install intel-media-va-driver`）。
- **Intel 显卡上的黑色横向条纹。** Mesa 的 Intel 驱动在视频尺寸变化时可能破坏 mpv 高质量缩放器的
  查找纹理。Lumen 在 Intel 渲染器上会避开这些缩放器；`LUMEN_NO_GPU_WORKAROUNDS=1` 可恢复 mpv
  的默认行为。
- **libmpv** 取自系统（`sudo apt install libmpv2`）。`LUMEN_LIBMPV=/path/to/libmpv.so.2` 可指定
  某个构建。
- `lumen --verbose` 在终端打印引擎消息；Ctrl+F1 显示最近的消息。
- 旧的 `SAMOVAR_LITE_*` 环境变量拼写仍然兼容。

## 开发

```sh
./install.sh --no-desktop                    # 只准备环境
uv pip install --python .venv/bin/python pytest ruff   # 或 .venv/bin/python -m pip install pytest ruff
.venv/bin/python -m pytest                   # 单元测试
.venv/bin/python tests/smoke.py              # 端到端测试，驱动真实窗口
ruff check . && ruff format --check .
```

代码不多：`lumen/app.py` 是窗口及其操作，`engine.py` 封装 libmpv 并渲染到 OpenGL 控件，
`widgets.py` 和 `skin.py` 绘制控件，`menus.py`、`playlist.py`、`dialogs.py` 从名字即可看出用途，
`i18n.py` 和 `zh_cn.py` 负责界面语言选择与简体中文词表。见 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 许可与致谢

Lumen 是自由软件，采用 [GNU 通用公共许可证第 3 版或更高版本](LICENSE)。它是 Ali Milani 的
[Samovar Lite](https://github.com/AliMilani/samovar-lite) 改名后的分支；原版权与许可保持不变。
本分支新增的 “Lumen” / “流明” 名称、简体中文翻译和应用图标不属于上游项目。

它建立在 [mpv](https://mpv.io) 和 [FFmpeg](https://ffmpeg.org)（播放）、
[Qt for Python](https://doc.qt.io/qtforpython-6/)（界面）以及
[python-mpv](https://github.com/jaseg/python-mpv)（连接两者）之上。

Lumen 是独立项目，与 Kakao Corp. 无关，也未获其认可；PotPlayer 是其产品与商标，此处仅用于说明
Lumen 的使用体验。所有控件都由本项目自己的代码绘制。
