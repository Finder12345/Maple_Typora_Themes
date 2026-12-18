#!/bin/bash
set -eu

src="$(cd "$(dirname "$0")" && pwd)/install/shika-ink.css"
themes="$HOME/Library/Application Support/abnerworks.Typora/themes"
dest="$themes/shika-ink.css"

if [[ ! -s "$src" || ! -d "$themes" ]]; then
    echo "请先完整解压安装包并打开一次 Typora。也可在偏好设置中打开主题文件夹，手动复制 install/shika-ink.css。" >&2
    exit 1
fi
if [[ -L "$dest" || ( -e "$dest" && ! -f "$dest" ) ]]; then
    echo "目标是链接或特殊文件，已停止安装。请检查 $dest" >&2
    exit 1
fi
if [[ -f "$dest" ]] && cmp -s "$src" "$dest"; then
    echo "已安装相同版本。请在 Typora 的「主题」菜单选择 Shika Ink。"
    exit 0
fi

stage=$(mktemp "$themes/.shika-ink.XXXXXX")
trap 'rm -f "$stage"' EXIT
cp "$src" "$stage"
if [[ -f "$dest" ]]; then
    backup=$(mktemp "$dest.bak.XXXXXX")
    cp "$dest" "$backup"
    echo "原主题已备份到 $backup"
fi
mv -f "$stage" "$dest"
echo "安装成功。请重启 Typora，在「主题」菜单选择 Shika Ink。"
