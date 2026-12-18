# 参与 Maple Typora Themes

## 报告问题

请先搜索 [已有问题](https://github.com/Finder12345/Maple_Typora_Themes/issues)。新建 Issue 时注明主题名和版本、操作系统、Typora 版本，以及能重现问题的最短 Markdown 示例。涉及字体或排版时，附上已启用的字体和脱敏截图。若使用 `.user.css`，请说明暂时停用后的结果。

## 提交修改

1. Fork 仓库，从 `dev` 创建工作分支，Pull Request 也以 `dev` 为目标。
2. 新主题请参考 [收录流程](docs/adding-themes.md) 和 [主题模板](templates/theme/)。修改已有主题时，先用它的 `sample.md` 和 [公共样例](examples/preview.md) 检查标题、大纲、表格、代码、任务列表和打印效果。
3. 说明改动原因及验证环境。视觉变化请附修改前后的截图，未测试的平台也请注明。
4. 若改动主题、安装脚本、授权文件或随包文档，按下方命令重新打包并提交对应 ZIP。仅改首页无需重新打包。

## 本地检查

在仓库根目录使用 Python 3.9 或更高版本。脚本只使用标准库。

```sh
python3 scripts/package_theme.py shika-ink
python3 scripts/package_theme.py tidebook
python3 scripts/check_themes.py
```

Windows 也可把 `python3` 换成 `py -3`。检查脚本验证 ZIP 内容、授权文件、README 链接与内嵌资源，在临时目录测试当前平台的安装脚本。新增主题时，先将预览图清单加入 [打包脚本](scripts/package_theme.py)。

## 来源与许可

提交前请确认你有权在 [GPL-3.0-only](LICENSE) 下贡献原创代码或文档。引入第三方代码、字体或图标时，请列出来源、具体版本、修改范围与适用许可，保留所需声明，并更新 [第三方清单](THIRD_PARTY_NOTICES.md)。若资源不能随包分发，请仅提供原作者的下载地址和安装方法。
