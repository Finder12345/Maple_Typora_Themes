# Maple Typora Themes

[全部主题](themes/README.md) · [字体与依赖](docs/dependencies/README.md) · [排版样例](examples/preview.md) · [收录新主题](docs/adding-themes.md)

| 主题 | 屏幕配色 | macOS / Windows |
| --- | --- | --- |
| [松墨 · Shika Ink 1.3](themes/shika-ink/README.md) | 固定深色，打印时切换为白底 | [下载松墨 ZIP](downloads/shika-ink-1.3.zip?raw=1) |
| [潮汐手记 · Tidebook 1.3](themes/tidebook/README.md) | 日潮与夜航，跟随系统切换 | [下载潮汐手记 ZIP](downloads/tidebook-1.3.zip?raw=1) |

## 松墨 · Shika Ink 1.3

深蓝灰纸面配上青玉色高亮和琥珀色章号，适合夜间写作和技术笔记。正文、大纲和目录自动编号，打印时保留层级并隐藏代码图标。

**[下载松墨 · macOS / Windows](downloads/shika-ink-1.3.zip?raw=1)**　[查看 CSS](themes/shika-ink/install/shika-ink.css)　[主题详情](themes/shika-ink/README.md)

![松墨深色屏幕预览，左侧为章节大纲，右侧展示青色高亮、引用、色值表与 CSS 代码块](themes/shika-ink/previews/dark.png)

[深色屏幕原图](themes/shika-ink/previews/dark.png)　[浅色打印预览](themes/shika-ink/previews/print.png)　[50 组语言图标](themes/shika-ink/previews/icons.png)　[打开示例文档](themes/shika-ink/sample.md)

## 潮汐手记 · Tidebook 1.3

日间是暖白纸面和落日帆影，夜间换成深蓝海面与弯月。标题、大纲和目录自动编号，代码块按语言显示图标。一个 CSS 文件包含两套配色，随系统外观切换。

**[下载潮汐手记 · macOS / Windows](downloads/tidebook-1.3.zip?raw=1)**　[查看 CSS](themes/tidebook/install/tidebook.css)　[主题详情](themes/tidebook/README.md)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="themes/tidebook/previews/dark.png">
  <img src="themes/tidebook/previews/light.png" alt="潮汐手记排版预览，左侧为灯塔大纲，右侧展示章节、引用、潮位表格和 Python 代码块" width="100%">
</picture>

[日潮 · 浅色原图](themes/tidebook/previews/light.png)　[夜航 · 深色原图](themes/tidebook/previews/dark.png)　[50 组语言图标](themes/tidebook/previews/icons.png)　[打开示例文档](themes/tidebook/sample.md)

预览由浏览器加载原版 CSS 和本地字体渲染。Typora 中的具体字号、侧栏宽度和换行会随设置变化。

## 一键安装

1. 先打开一次 Typora，再退出。选择一款主题下载并**完整解压**，保留脚本旁的 `install` 文件夹。安装两款主题时分开解压，各运行一次安装脚本。
2. 按系统双击对应文件。安装仅在当前用户的主题目录中进行，无需联网或管理员权限。

   | 系统 | 双击运行 | 默认主题目录 |
   | --- | --- | --- |
   | macOS | `Install-macOS.command` | `~/Library/Application Support/abnerworks.Typora/themes/` |
   | Windows | `Install-Windows.cmd` | `%APPDATA%\Typora\themes\` |

3. 重新打开 Typora，在「主题」中选择 **Shika Ink** 或 **Tidebook**。若希望 Tidebook 始终跟随系统外观，浅色和深色主题都选 Tidebook。

已有同名主题且内容不同时，安装脚本会在原目录生成 `主题名.css.bak.*` 备份。重复安装相同文件不会新增备份，个人设置 `主题名.user.css` 会保留。

**系统拦截脚本或使用自定义目录时**，在 Typora 的「偏好设置 → 外观 → 打开主题文件夹」中找到实际目录。手动备份旧版，再把解压出的 `install/shika-ink.css` 或 `install/tidebook.css` 复制到该目录的顶层，重启并选择相应主题。可参考 [Typora 官方安装说明](https://support.typora.io/About-Themes/)。

## 字体与图标

两款主题都可离线使用。字体为可选项，安装包不含字体。安装后请重启 Typora。

| 用途 | 推荐下载 | 缺少时的表现 |
| --- | --- | --- |
| 中文正文 | [霞鹜文楷 Regular](https://github.com/lxgw/LxgwWenKai/releases/download/v1.530/LXGWWenKai-Regular.ttf) | 尝试 GB Fusion 等本地字体 |
| 代码、章节编号、标题中的西文 | [Maple Mono TTF](https://github.com/subframe7536/maple-font/releases/download/v7.9/MapleMono-TTF.zip) | 代码回退到系统等宽字体 |
| 松墨侧栏中文粗体 | [霞鹜文楷 GB Fusion Bold](https://github.com/lxgw/LxgwWenkaiGB-Fusion/releases/latest) | 自动回退，可省略 |
| 内嵌图标 | [松墨](themes/shika-ink/previews/icons.png) · [潮汐手记](themes/tidebook/previews/icons.png) | 无需安装图标包或 Nerd Fonts |

[字体安装指南](docs/dependencies/fonts.md) · [松墨使用说明](themes/shika-ink/README.md) · [潮汐手记使用说明](themes/tidebook/README.md)
