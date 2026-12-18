# 潮汐手记 · Tidebook 1.3

适合中文长文、读书笔记和技术文档。首个一级标题旁是海岸插画，二至六级标题自动编号。打印时切换到浅色纸面，隐藏标题插画和代码图标。

## 安装

打开过一次 Typora 后退出，完整解压安装包。在 macOS 双击 `Install-macOS.command`，在 Windows 双击 `Install-Windows.cmd`。重启后在「主题」菜单选择 **Tidebook**。如果分别设置了浅色和深色主题，两边都选择 Tidebook。

也可按 [Typora 官方说明](https://support.typora.io/About-Themes/) 打开主题文件夹，把 [tidebook.css](install/tidebook.css) 单独复制到顶层。使用自定义目录或系统限制脚本运行时，采用这种方式即可。

## 日潮与夜航

下图用浏览器加载原版 CSS 渲染，内容取自 [sample.md](sample.md)。在 Typora 中打开样例并显示大纲，即可对照标题、侧栏、表格和代码配色。窗口宽度不超过 600 像素时，标题插画会自动隐藏。

![日潮 · 暖白纸面和日间海岸插画](previews/light.png)

![夜航 · 深蓝纸面和月夜海岸插画](previews/dark.png)

## 字体

主题离线可用，字体从操作系统读取。安装包不会安装或替换字体。

| 位置 | 首选字体 | 备用字体 |
| --- | --- | --- |
| 正文和标题中的中文 | [霞鹜文楷 LXGW WenKai](https://github.com/lxgw/LxgwWenKai/releases/latest) | LXGW WenKai GB Fusion、霞鹜文楷、Kaiti SC、PingFang SC、Noto Serif CJK SC、serif |
| 标题、表格和大纲中的西文 | [Maple Mono](https://github.com/subframe7536/maple-font/releases/latest)，常规与粗体 | Maple Mono NF、NF CN 的本地字形及中文字体栈 |
| 代码、行内代码和编号 | Maple Mono | Maple Mono NF、Maple Mono NF CN、Menlo、SFMono-Regular、Consolas、monospace |

`Tidebook Latin` 是 CSS 为 Maple Mono 的部分字符定义的本地别名，无需另找字体文件。要接近预览效果，安装 `LXGWWenKai-Regular.ttf` 和 Maple Mono 的 Regular、Bold 即可。

## 内嵌图标

CSS 中的 **60 个 SVG** 包含 50 个语言图标、1 个通用代码图标、日夜两套标题插画与侧栏灯塔、两种任务勾选标记、波浪分隔线，以及快速打开窗口的搜索和文件图标。侧栏展开按钮等界面图标沿用 Typora 自带资源。

![Tidebook 代码语言与内嵌 SVG 图标对照表](previews/icons.png)

代码块识别 149 种标签写法，包含别名。例如 `python` 和 `py`、`javascript` 和 `js` 分别共用图标。没有匹配时，普通代码块显示通用图标。无需下载图标包、安装 Nerd Fonts 或使用 CDN。

## 调整与还原

在 Typora 的主题文件夹中创建 [主题专用的覆盖文件](https://support.typora.io/Add-Custom-CSS/) `tidebook.user.css`，按需保留以下设置。

```css
:root {
  --tb-width: 58rem;       /* 缩窄正文区域，默认 63rem */
  --reading-stroke: 0px;   /* 关闭正文补笔 */
}
```

更新时，脚本会将内容不同的旧版备份为 `tidebook.css.bak.*`，保留个人设置。要还原，退出 Typora，移走现用 CSS，将所需备份改名为 `tidebook.css` 后重启。要卸载，切换到其他主题后移走 `tidebook.css` 即可。

## 许可证

项目原创部分采用 GPL-3.0-only。仓库根目录和解压后的安装包中均附有 `LICENSE`、`THIRD_PARTY_NOTICES.md` 和 `LICENSES/`。第三方内容沿用各自许可。
