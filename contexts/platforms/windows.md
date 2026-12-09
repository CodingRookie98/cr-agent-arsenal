## 平台补充规范 (Windows)

- **Shell 与路径**：默认使用 PowerShell (`pwsh`)，避免直接假设 bash 专用语法（如 heredoc `<<EOF`、`grep`/`awk`/`sed` 默认存在）；跨工具路径注意反斜杠转义与含空格路径引号。
- **代码检索优先**：本机已安装 `rg` (ripgrep) / `fd` 时，优先用于文本搜索与 `.gitignore` 感知文件发现，替代 `Select-String` / `findstr` / `Get-ChildItem -Recurse`；多条独立只读检索尽量合并为单次命令执行。
- **编码与换行**：读写脚本与配置文件时显式使用 UTF-8（无 BOM），注意 CRLF/LF 差异；输出中文出现乱码时显式配置 UTF-8 输出编码。
