## 平台补充规范 (Linux)

- **Shell 与工具链**：遵循 POSIX / bash 习惯；代码检索优先使用 `rg` (ripgrep) / `fd`（不可用时回退 `grep` / `find`），多条独立只读检索尽量合并为单次命令执行。
- **路径与权限**：注意路径大小写敏感；新建可执行脚本需具备标准 shebang（如 `#!/usr/bin/env bash`、`#!/usr/bin/env python3`）与可执行权限，默认使用 UTF-8 编码与 LF 换行。
