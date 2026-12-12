# Skills Manager

针对各智能体环境（OpenCode、Claude Code、Cursor 等）的技能批量包管理工具。基于 `npx skills` 底层能力，通过预设集合实现一键批量安装、卸载与查看。

## 目录结构

```text
skills-manager/
├── skills_manager.py            # 核心管理 CLI 脚本
├── collections/                 # 技能预设清单配置 (JSON)
│   ├── common.json              # 基础通用技能集 (默认)
│   ├── cr-agent-arsenal.json      # 本仓库原创工业级核心技能集
│   ├── frontend.json            # 前端研发与设计增强
│   ├── coding.json              # 通用编码工程与架构技能集
│   ├── video_creation.json      # 视频与媒体创作
│   ├── ppt.json                 # 演示文稿生成与转换 (frontend-slides / ppt-master)
│   └── document-illustrator.json # 文档智能配图与风格插画生成
└── skills_collection.md         # 候选优质技能库参考
```

## 来源组收录判据 (Source-Group Inclusion Criteria)

预设来源组的收录判据以 [`docs/reference/rules/source-group-inclusion.md`](../../docs/reference/rules/source-group-inclusion.md) 为唯一事实来源（缺省预设 `common` 的四条准入、唯一例外边界、厂商／产品专用套件去向与登记同步口径）。新增或变更 `collections/*.json` 中的来源组前，须先核对该判据。

## 使用方法

`-f/--file` 支持一次传入多个预设（如 `-f common coding` 或 `-f common -f coding`），多个配置会按输入顺序合并后统一处理。

### 1. 查看已配置技能
```bash
# 查看默认通用技能配置 (collections/common.json)
python3 skills_manager.py list

# 查看指定预设 (可直接使用名称无需路径或后缀)
python3 skills_manager.py list -f cr-agent-arsenal
python3 skills_manager.py list -f frontend
python3 skills_manager.py list -f ppt
python3 skills_manager.py list -f document-illustrator

# 同时查看多个预设 (多个配置会按输入顺序合并)
python3 skills_manager.py list -f common coding
```

### 2. 为目标智能体批量安装技能
```bash
# 为 opencode 安装通用技能 (干跑测试)
python3 skills_manager.py install -a opencode --dry-run

# 真正执行安装
python3 skills_manager.py install -a opencode

# 安装特定预设
python3 skills_manager.py install -a opencode -f cr-agent-arsenal
python3 skills_manager.py install -a opencode -f frontend
python3 skills_manager.py install -a opencode -f ppt

# 同时安装多个预设 (多个配置会按输入顺序合并，干跑测试)
python3 skills_manager.py install -a opencode -f common coding --dry-run

# 安装特定单个技能
python3 skills_manager.py install -a opencode -s agent-browser
```

### 3. 批量卸载技能
```bash
# 卸载指定配置中定义的所有技能
python3 skills_manager.py uninstall -a opencode

# 卸载单个技能
python3 skills_manager.py uninstall -a opencode -s agent-browser
```
