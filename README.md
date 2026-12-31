# 取景 · 导演虚拟摄影棚

取景是一套运行在本机的三维预演工具。用普通话或文字描述布景，安排演员走位，再像摄影师一样边拍边移动、转头和跟焦。拍完可以回看原片，导出 MP4 和逐帧记录。

**[Mac 自动下载器](https://github.com/wybwyb24/DirectorStudio/archive/refs/tags/v1.8.zip)**　·　[完整版分卷](https://github.com/wybwyb24/DirectorStudio/releases/tag/v1.8)　·　[两页图文说明](https://github.com/wybwyb24/DirectorStudio/releases/download/v1.8/DirectorStudio-v1.8-Guide.pdf)

![站台夜戏的现场掌机画面，取景器下方有移机、速度、跟焦和录制控制](media/operator.webp)

演员可以按走位表演，摄影师在录制中自己选择何时推近、转向和移焦。也可以预设滑轨、摇臂或机械臂，试走合适后再开机。

## Mac 自动下载

[下载小工具 ZIP](https://github.com/wybwyb24/DirectorStudio/archive/refs/tags/v1.8.zip)，解压后双击 **下载取景完整版.command**。它会从本项目的 GitHub 发布页依次下载两卷并校验，把完整 ZIP 放在同一个文件夹。中断后重新双击可续传。

双击生成的完整 ZIP，解压后双击 **打开摄影工作台.command**。下载器和工作台需要 Python 3.9 或更高版本。若系统不允许启动下载器，请用下面的手动方式。

## 手动下载

完整 ZIP 共 3.07 GB，含程序源码、本机模型、素材、示例、操作录屏和使用说明。下载前请给分卷、合并和解压预留约 10 GB 空间。

1. 下载 [分卷 001](https://github.com/wybwyb24/DirectorStudio/releases/download/v1.8/DirectorStudio-v1.8-full.zip.001) 和 [分卷 002](https://github.com/wybwyb24/DirectorStudio/releases/download/v1.8/DirectorStudio-v1.8-full.zip.002)。两个分卷都需要，先不要解压。
2. 下载 [离线合并页](https://github.com/wybwyb24/DirectorStudio/releases/download/v1.8/DirectorStudio-Join.html)，用桌面版 Chrome 打开。选中两个分卷，通过校验后点「保存完整版 ZIP」。文件只在本机处理。
3. 双击生成的 ZIP，进入解压后的文件夹。在 Mac 上双击 **打开摄影工作台.command**。如果网页没有自动打开，把终端显示的本机地址复制到 Chrome。

也可以用支持分卷的解压工具打开 `.001`。仓库首页的 Code → Download ZIP 和发布页的 Source code 只含下载器、说明和合并工具，完整工作台请从上面的发布附件获取。

## 试拍一场戏

点「一句话搭景」，输入下面这段话，或者点「说话搭景」，允许使用麦克风，看到「正在听」再说。

> 客厅宽八米，深六米。左边放一张沙发，中间放茶几，电视在沙发对面。女主坐在沙发上，男主站在茶几旁。

检查俯视图，确认有两位演员和三件道具。听错了可以直接改字，也可以把道具拖到合适的位置。点「再补一句」保留摆位，接着说下面这句。

> 后墙开一扇门。男主从门口走到茶几旁，用三秒。

- **排练**  在「看机位」里点「排练」，观察演员是否被挡住。需要细调就进入「布景与走位」。
- **开机**  点「进入拍摄」→「掌机」→「录制」。演员按设定的路线走。点「前推」持续移动，点「停」停下机位，拍摄继续。
- **转向与跟焦**  单击取景器后松手，移动鼠标转头。右键或 Esc 退出自由看。点演员姓名对焦一次，选择「调焦」后用滚轮跟焦。
- **收片**  点「停止保存」或等定时结束，点「回看」检查动作。勾选镜头后点「导出」取得 MP4。原片无声。

## 运行与保存

- 完整摄影工作台以 Mac 为主，需要 Python 3.9 或更高版本，以及支持 WebGL2 和 H.264 视频编码的桌面浏览器。推荐 Chrome。
- 千问语义分析需要 Apple 芯片和 macOS 13.3 或更高版本。增强听写需要 macOS 15.5 或更高版本。搭景页可查看当前可用能力。下载后可离线使用，无需 GPT 账号或 API 密钥。
- 只想搭景时，可用桌面 Chrome 直接打开包里的 `取景/一句话搭景.html`。离开前点「下载工程」保存 `.studio.json`，之后可拖进待机的摄影工作台。
- 工作台把工程与镜头保存在 `取景/我的影棚`。退出前先保存，再双击 **停止摄影工作台.command**。请勿把自己的资料库一起转发。
- 详细说明见包内的 `使用说明.md`。素材、程序依赖和模型的来源及许可说明分别在 `取景/licenses`、`取景/本机理解` 和 `取景/本机听写` 中。

## 核对文件

[分卷及附件的 SHA-256 清单](https://github.com/wybwyb24/DirectorStudio/releases/download/v1.8/SHA256SUMS.txt)

还原后的完整 ZIP 为 **3,072,013,510 字节**，SHA-256 为

```text
11e1722b15e225aafa9d934c9292cdce6d9c46f46aeb030d86645422c95b429b
```
