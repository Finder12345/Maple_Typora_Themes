# 松墨 · Shika Ink 1.3

松墨以深蓝灰为底，青玉色标出重点，琥珀色标出引用和当前章节。一级标题居中，二至六级标题自动编号。正文、大纲与文内目录分别计数，写作时不必手动输入章号。

## 安装

先运行一次 Typora 并退出。完整解压安装包，保留 `install/` 文件夹，在 macOS 双击 `Install-macOS.command`，在 Windows 双击 `Install-Windows.cmd`。重启 Typora，选择 **主题 → Shika Ink**。

遇到系统拦截或使用自定义目录时，按 [Typora 官方说明](https://support.typora.io/About-Themes/) 打开主题文件夹，备份旧版后将 [shika-ink.css](install/shika-ink.css) 复制到顶层。仅需这一个文件，不必先安装其他 Shika 主题。

## 屏幕与打印

以下预览在浏览器中加载原版 CSS，分别使用屏幕和打印样式渲染。打开 [sample.md](sample.md) 可以在 Typora 里对照效果。若要显示示例中的青色高亮，请在 Typora 中启用高亮语法。

### 深色屏幕

屏幕配色固定为深色。标题按层级区分编号颜色，侧栏用橙色标记当前章节。

列表序号、项目符号和待办框按缩进层级取用二至六级标题的编号色。屏幕上会混入少量底色，让正文更醒目。混合嵌套时继续按层级配色，第五层及更深层沿用六级标题的颜色。

![松墨深色屏幕预览，包含大纲、圆角高亮、引用、色值表和 CSS 代码块](previews/dark.png)

### 浅色打印

打印样式改为白底深字，保留章节编号和表格，隐藏代码块图标和语言标签。下图展示打印样式，实际分页与页边距取决于导出设置。

![松墨浅色打印样式预览](previews/print.png)

## 字体

全部字体从本机读取，无必装项。安装包不附带字体。需要接近预览效果时，安装下列字体后重启 Typora。

| 用途 | 推荐字体 | 备用方案 |
| --- | --- | --- |
| 中文正文 | [霞鹜文楷 Regular](https://github.com/lxgw/LxgwWenKai/releases/latest) | GB Fusion、苹方、Noto Serif CJK SC 或系统衬线字体 |
| 代码、编号和西文标题 | [Maple Mono](https://github.com/subframe7536/maple-font/releases/latest) 的 Regular 和 Bold | Maple Mono NF，代码还可回退至 Menlo、SFMono-Regular、Consolas 或系统等宽字体 |
| 侧栏中文粗体 | [霞鹜文楷 GB Fusion Bold](https://github.com/lxgw/LxgwWenkaiGB-Fusion/releases/latest) | 可直接省略，侧栏会尝试其他本地字体 |
| 中文标题和表格 | 系统界面字体 | 苹方、Noto Sans CJK SC 或系统无衬线字体 |

`Shika Sidebar Han` 和 `Shika Sidebar Latin` 是 CSS 内部的字体别名。前者匹配 `LXGWWenKaiGBFusion-Bold`，后者会查找 Maple Mono、NF 或 NF CN。GB Fusion 的[上游项目已归档](https://github.com/lxgw/LxgwWenkaiGB-Fusion)，仅需正文和代码排版时，安装前两项即可。

## 图标

### 链接图标

照常写 Markdown，松墨会在链接文字前显示对应的网站图标，颜色和大小随文字变化。下面这行会显示 GitHub 图标和仓库名。

```markdown
[openai/codex-universal](https://github.com/openai/codex-universal)
```

![松墨中的 GitHub 仓库链接和 20 组站点图标](previews/links.png)

图标内嵌在 CSS 中，离线可用。普通链接和 Typora 自动识别的网址都按目标域名匹配，包括 GitHub 仓库、Gist 和 GitHub Docs。粘贴完整网址时会保留原文。

未收录的域名、图片链接和页内锚点保持原样。对于 `[名称][id]` 这类引用式链接，编辑器没有在链接处提供目标域名，因此不显示图标。展开链接语法、打印或导出 PDF 时也会隐藏图标。

### 代码与界面图标

除 20 组站点图标外，主题还内嵌 **57 个 SVG**，包括 50 组语言图标、1 个通用代码图标，以及任务勾选、快速打开、查找和替换各 2 个图标。无需安装图标字体，侧栏原生图标由 Typora 提供。

语言图标和名称并排显示在代码块左上角，名称保留原有大小写。编辑时，输入框内的文字居中，框宽随语言名和窗口宽度调整。打印和导出 PDF 时隐藏图标和语言名。

代码块共识别 149 种语言标签写法，含 `js` / `javascript`、`py` / `python` 等别名。普通代码块未匹配标签时显示通用图标。

![松墨的 50 组代码语言图标](previews/icons.png)

## 个性化与还原

在主题文件夹创建 [shika-ink.user.css](https://support.typora.io/Add-Custom-CSS/)，按需调整下列值。

```css
:root {
  --sh-width: 58rem;      /* 正文最大宽度，默认 65rem */
  --sh-leading: 1.65;     /* 正文行高，默认 1.43 */
  --sh-link-icon-size: 1em; /* 站点图标大小，默认 .875em */
  --sh-link-icons: inline; /* 改为 none 隐藏站点图标 */
  --sh-outline-row: 34px; /* 大纲行高，默认 30px */
  --reading-stroke: 0px;  /* 关闭正文补笔 */
}
```

安装脚本会把内容不同的旧版备份为 `shika-ink.css.bak.*`，保留 `shika-ink.user.css`。还原时退出 Typora，移走现用 CSS，将所需备份改名为 `shika-ink.css`。卸载时先切换到其他主题，再移走 `shika-ink.css`。

## 来源

松墨基于定制的 Shika with Counter 和对应用户样式，沿用 Drake、G2、Vue-dark、Nightnew、Ayu 的部分样式与配色思路。部分上游版本的许可记录仍待核实。

项目原创部分采用 GPL-3.0-only。仓库根目录和解压后的安装包中均附有 `LICENSE`、`THIRD_PARTY_NOTICES.md` 和 `LICENSES/`。第三方内容沿用各自许可。
