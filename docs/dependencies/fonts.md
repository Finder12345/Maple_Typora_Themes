# 霞鹜文楷与 Maple Mono

[松墨](../../themes/shika-ink/README.md) 和 [潮汐手记](../../themes/tidebook/README.md) 都在本机查找字体。未安装推荐字体时会使用其他可用字体，内嵌图标仍可显示。

## 下载

| 字体项目 | 官方文件 | 建议安装 |
| --- | --- | --- |
| [霞鹜文楷](https://github.com/lxgw/LxgwWenKai/releases/latest) | [LXGWWenKai-Regular.ttf](https://github.com/lxgw/LxgwWenKai/releases/download/v1.530/LXGWWenKai-Regular.ttf) | 中文正文选常规版 `Regular`，不需要等宽版 `Mono` |
| [Maple Mono](https://github.com/subframe7536/maple-font/releases/latest) | [MapleMono-TTF.zip](https://github.com/subframe7536/maple-font/releases/download/v7.9/MapleMono-TTF.zip) | 解压并选取 `Regular` 和 `Bold` 两个 TTF 字体 |

两款主题都支持 Maple Mono NF。只有 NF CN 时，松墨的侧栏可使用其中的西文字形，但代码区仍可能回退到系统等宽字体。字体文件安装到操作系统，Typora 的主题目录里只放 CSS 和主题资源。

松墨的侧栏另会查找 [霞鹜文楷 GB Fusion Bold](https://github.com/lxgw/LxgwWenkaiGB-Fusion/releases/latest)。这个[字体项目已归档](https://github.com/lxgw/LxgwWenkaiGB-Fusion)，想要预览里的侧栏粗体时再安装 `LXGWWenKaiGBFusion-Bold.ttf` 即可。普通正文无需此字体。

## macOS

双击下载或解压得到的字体文件，在「字体册」预览中点「安装」。也可以把多个字体文件一起拖入「字体册」。如果已有同名字体，先检查是否已启用。详见 [Apple 字体册指南](https://support.apple.com/zh-cn/guide/font-book/fntbk1000/mac)。

## Windows

先将 ZIP 全部解压。选中要安装的 `.ttf` 文件，右键选择「安装」。若当前菜单没有该选项，可打开「显示更多选项」。详见 [Microsoft 字体管理指南](https://support.microsoft.com/zh-cn/windows/experience/personalization/manage-fonts-in-windows)。

## 验证

完全退出并重启 Typora，打开 [Shika Ink 样例](../../themes/shika-ink/sample.md) 或 [Tidebook 样例](../../themes/tidebook/sample.md)。看正文的楷体笔画，再对比侧栏、章节编号和代码中的等宽数字。若字体没有变化，在系统字体列表中确认 `LXGW WenKai` 和 `Maple Mono` 已启用，检查自定义 CSS 是否覆盖了字体。
