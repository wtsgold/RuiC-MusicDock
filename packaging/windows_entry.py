"""PyInstaller 打包入口：双击 exe 即启动 Web 服务并打开浏览器。"""

import sys

# 输出被重定向到文件/管道时，Windows 默认编码可能不是 UTF-8，打印中文会崩
for stream in (sys.stdout, sys.stderr):
    if stream is not None and hasattr(stream, "reconfigure"):
        stream.reconfigure(encoding="utf-8", errors="replace")

from musicdock.cli import main  # noqa: E402

if __name__ == "__main__":
    sys.exit(main())
