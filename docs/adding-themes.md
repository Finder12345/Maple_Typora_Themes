# 收录一套主题

在 VS Code 中把 [templates/theme](../templates/theme/) 文件夹复制到 [themes](../themes/)，再把副本改成主题名。下面以虚构的 `maple-paper` 为例。

```text
themes/maple-paper/
├── README.md                 主题来源、版本、安装步骤、依赖和授权
├── install/                  复制这里的内容到 Typora
│   ├── maple-paper.css       浅色入口
│   ├── maple-paper-dark.css  深色入口（如有）
│   └── maple-paper/          两个入口共用的资源
│       ├── fonts/
│       ├── images/
│       └── styles/
├── docs/                     主题专属说明、上游文档和许可文件（按需）
└── previews/                 预览截图（按需）
```

- **命名**　目录名使用小写英文字母和连字符。新建入口 CSS 时也沿用这个规则。浅色、深色等变体放在同一套主题里。
- **资源**　导入已有主题时保留原始文件名与相对路径。例如 CSS 引用了 `url("./maple-paper/fonts/body.woff2")`，字体就放在 `install/maple-paper/fonts/body.woff2`。只有一个 CSS 的主题无需创建资源目录。
- **文档**　专属说明放在主题目录内。多套主题共用的安装教程只写一份，放入 [docs/dependencies](dependencies/)，从各主题说明链接过去。
- **登记**　填好主题说明，保留上游署名和许可文件，最后在 [主题索引](../themes/README.md) 添加一行。

## 更新单文件主题安装包

在仓库根目录按主题选择一条命令。

```bash
python3 scripts/package_theme.py shika-ink
python3 scripts/package_theme.py tidebook
```

脚本从 CSS 文件头读取版本号，把对应 CSS、双平台安装脚本、说明、样例、预览图、许可证和来源声明打包到 `downloads/`。版本变化时同步更新首页和主题索引的下载链接。原有的 `python3 scripts/package-tidebook.py` 仍可使用。打包后运行 `python3 scripts/check_themes.py`，详见 [贡献指南](../CONTRIBUTING.md)。

若要接入新的单文件主题，确认两个安装脚本都指向自己的 CSS 文件，在 [打包脚本](../scripts/package_theme.py) 的 `PREVIEWS` 中登记预览图名称。多文件主题还需要把额外资源加入安装和打包流程。
