<p align="center">
  <img src="docs/assets/maple.svg" width="100%" alt="Maple Typora Themes · 松林、远山和暮色中的帆船">
</p>

<p align="center">
  <a href="LICENSE"><img alt="GPL-3.0-only" src="https://img.shields.io/badge/license-GPL--3.0-79bfae?style=flat&amp;labelColor=26394d"></a>
  <a href="https://github.com/Finder12345/Maple_Typora_Themes/stargazers"><img alt="GitHub Stars" src="https://img.shields.io/github/stars/Finder12345/Maple_Typora_Themes?style=flat&amp;logo=github&amp;labelColor=26394d&amp;color=f1b77d"></a>
  <a href="https://github.com/Finder12345/Maple_Typora_Themes/forks"><img alt="GitHub Forks" src="https://img.shields.io/github/forks/Finder12345/Maple_Typora_Themes?style=flat&amp;labelColor=26394d&amp;color=86cabb"></a>
  <a href="https://github.com/Finder12345/Maple_Typora_Themes/issues"><img alt="GitHub Issues" src="https://img.shields.io/github/issues/Finder12345/Maple_Typora_Themes?style=flat&amp;labelColor=26394d&amp;color=a8c4e2"></a>
  <a href="https://github.com/Finder12345/Maple_Typora_Themes/commits/dev"><img alt="dev 最近提交" src="https://img.shields.io/github/last-commit/Finder12345/Maple_Typora_Themes/dev?style=flat&amp;labelColor=26394d&amp;color=c6b2df"></a>
</p>

<p align="center">
  <strong>为中文长文与代码笔记设计的 Typora 主题</strong><br>
  章节自动编号 · 50 组代码图标 · 单文件离线使用
</p>

<p align="center">
  <a href="#快速安装">安装</a> · <a href="#命令行安装">命令行</a> · <a href="#字体与个性化">字体</a> · <a href="CONTRIBUTING.md">贡献</a> · <a href="https://github.com/Finder12345/Maple_Typora_Themes/issues/new/choose">反馈</a>
</p>

<table>
  <tr>
    <th width="50%"><a href="themes/shika-ink/README.md">松墨 · Shika Ink</a></th>
    <th width="50%"><a href="themes/tidebook/README.md">潮汐手记 · Tidebook</a></th>
  </tr>
  <tr>
    <td align="center">
      <a href="themes/shika-ink/previews/dark.png"><img src="themes/shika-ink/previews/dark.png" width="92%" alt="松墨深色编辑区、章节大纲和代码块"></a>
    </td>
    <td align="center">
      <a href="themes/tidebook/previews/light.png"><img src="themes/tidebook/previews/light.png" width="100%" alt="潮汐手记日潮模式、海岸插画与灯塔侧栏"></a>
    </td>
  </tr>
  <tr>
    <td align="center">
      深色写作 · 白底打印<br>
      <strong><a href="downloads/shika-ink-1.3.zip?raw=1">↓ 下载 v1.3</a></strong> · <a href="themes/shika-ink/previews/print.png">打印</a>
    </td>
    <td align="center">
      日潮夜航 · 跟随系统<br>
      <strong><a href="downloads/tidebook-1.3.zip?raw=1">↓ 下载 v1.3</a></strong> · <a href="themes/tidebook/previews/dark.png">夜航</a>
    </td>
  </tr>
</table>

<p align="center">
  <a href="themes/README.md">主题索引</a> · <a href="themes/shika-ink/previews/icons.png">松墨图标</a> · <a href="themes/tidebook/previews/icons.png">潮汐图标</a> · <a href="examples/preview.md">排版样例</a>
</p>

## 快速安装

两款主题可以共存。先启动一次 Typora 并退出，再选择一种安装方式。

1. 下载 [松墨 ZIP](downloads/shika-ink-1.3.zip?raw=1) 或 [潮汐手记 ZIP](downloads/tidebook-1.3.zip?raw=1)，**完整解压**并保留 `install/` 文件夹。
2. macOS 双击 `Install-macOS.command`，Windows 双击 `Install-Windows.cmd`。
3. 重启 Typora，在「主题」中选择 **Shika Ink** 或 **Tidebook**。若希望潮汐手记一直跟随系统外观，浅色和深色主题都选 Tidebook。

<details>
<summary><strong>只复制 CSS · 适合自定义目录或系统拦截脚本时使用</strong></summary>

在 Typora 的「偏好设置 → 外观 → 打开主题文件夹」里找到实际目录。先备份同名文件，再将 [shika-ink.css](themes/shika-ink/install/shika-ink.css) 或 [tidebook.css](themes/tidebook/install/tidebook.css) 放到目录顶层。每款只需一个 CSS，重启后即可选择。参见 [Typora 官方安装说明](https://support.typora.io/About-Themes/)。

默认主题目录

- macOS<br>`~/Library/Application Support/abnerworks.Typora/themes/`
- Windows<br>`%APPDATA%\Typora\themes\`

</details>

## 命令行安装

已安装 Git 时，可从 `dev` 获取主题。在终端运行下面两行，已有仓库则直接进入仓库根目录。

```sh
git clone --depth 1 --branch dev https://github.com/Finder12345/Maple_Typora_Themes.git
cd Maple_Typora_Themes
```

选择平台，**每行安装一款**。执行后重启 Typora 选择主题。

**macOS · 终端**

```bash
bash themes/shika-ink/Install-macOS.command
bash themes/tidebook/Install-macOS.command
```

**Windows · PowerShell**

```powershell
.\themes\shika-ink\Install-Windows.cmd
.\themes\tidebook\Install-Windows.cmd
```

<details>
<summary><strong>更新、回退和卸载</strong></summary>

- **更新**　在上面克隆的仓库中运行 `git pull --ff-only`，再执行需要的安装命令。安装脚本遇到内容不同的同名文件时会先保存 `.css.bak.*` 备份，重复安装同一文件不会产生新备份。
- **回退**　退出 Typora，在主题文件夹移走当前 CSS，把所需备份改回原文件名。例如将 `shika-ink.css.bak.XXXXXX` 改为 `shika-ink.css`。
- **卸载**　切换到其他主题，移走对应 CSS。个人配置文件可保留。

</details>

## 字体与个性化

推荐用 **霞鹜文楷** 排中文正文，**Maple Mono** 排代码和章号。松墨侧栏还可使用霞鹜文楷 GB Fusion Bold。未安装时会自动选用本地备用字体。图标已内嵌，安装包不含字体。[查看字体下载与安装指南 →](docs/dependencies/fonts.md)

把个性化设置写入主题文件夹的 `shika-ink.user.css` 或 `tidebook.user.css`，更新不会覆盖。打开 [松墨样例](themes/shika-ink/sample.md) 或 [潮汐样例](themes/tidebook/sample.md) 即可对照。预览图由浏览器加载原版 CSS 渲染，实际字号和换行随 Typora 设置变化。

<details>
<summary><strong>示例 · 调整版心、行距与标题插画</strong></summary>

松墨 · `shika-ink.user.css`

```css
:root {
  --sh-width: 58rem;
  --sh-leading: 1.65;
}
```

潮汐手记 · `tidebook.user.css`

```css
:root {
  --tb-width: 58rem;
  --tb-scene: none;
  --tb-art-width: 0px;
}
```

</details>

## 参与贡献

欢迎提交主题、改进排版或报告兼容性问题。请先阅读 [贡献指南](CONTRIBUTING.md)，再按 [主题模板](templates/theme/) 整理文件。开发分支为 `dev`。

[提交问题](https://github.com/Finder12345/Maple_Typora_Themes/issues/new/choose) · [查看 Pull Requests](https://github.com/Finder12345/Maple_Typora_Themes/pulls) · [打包说明](docs/adding-themes.md)

## 许可证

© 2026 Finder12345 与项目贡献者。原创代码和文档采用 [GNU GPL v3.0 only](LICENSE)（`GPL-3.0-only`）。第三方内容沿用原许可。松墨部分上游样式的授权记录尚待核实，详见 [来源与第三方声明](THIRD_PARTY_NOTICES.md)。
