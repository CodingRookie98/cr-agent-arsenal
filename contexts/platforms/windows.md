## 平台补充规范 (Windows)

- **Shell 与路径**：默认使用 PowerShell (`pwsh`)，避免直接假设 bash 专用语法（如 heredoc `<<EOF`、`awk`/`sed` 默认存在）；跨工具路径注意反斜杠转义与含空格路径引号。
- **代码检索优先**：优先使用 `rg` (ripgrep) 与 `fd`（不可用时用 `rg --files`）进行文本搜索和 `.gitignore` 感知文件发现，替代 `Select-String` / `findstr` / `Get-ChildItem -Recurse`；多条独立只读检索尽量合并为单次命令执行。
- **UNIX 工具集 (`uutils coreutils`)**：已安装 `uutils coreutils` 并在 `PATH` 时，可直接使用 `head`、`tail`、`wc`、`cut`、`uniq`、`tr`、`comm`、`paste`、`nl`、`split`、`stat`、`touch`、`realpath`、`sha256sum`、`base64`、`xargs`、`grep`、`find` 等（不含 `awk`/`sed`/`diff`）；被 `pwsh` 内置别名或函数遮蔽的命令（`sort`、`ls`、`cat`、`cp`、`mv`、`rm`、`tee`、`pwd`、`echo`、`mkdir`、`rmdir`、`sleep`）须显式加 `.exe` 后缀（如 `sort.exe`）。
- **现代 CLI 优先**：已安装并在 `PATH` 时，JSON/YAML/TOML/XML 查询与修改优先用 `jq` / `yq`；AST 级语法感知搜索与重构优先用 `ast-grep`（`sg` 已弃用，避免使用）；正则文本替换优先用 `sd`；任务编排遵循项目 `justfile` 并用 `just`；`delta` 仅作交互 diff 美化（非 TTY 自动透传）。
- **编码与换行**：读写脚本与配置文件时显式使用 UTF-8（无 BOM），注意 CRLF/LF 差异；输出中文出现乱码时显式配置 UTF-8 输出编码。
