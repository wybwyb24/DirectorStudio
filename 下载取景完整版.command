#!/bin/zsh
cd -- "${0:A:h}" || exit 1
if ! command -v python3 >/dev/null; then
  print '完整版需要 Python 3.9 或更新版本。先安装 Python 3，再打开下载器。'
  exit 1
fi
exec /usr/bin/env python3 -B ./download.py
