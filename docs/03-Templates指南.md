# Templates 指南

## 📋 目录

- [什么是 Templates](#什么是-templates)
- [插件系统](#插件系统)
- [使用现有模板](#使用现有模板)
- [创建自定义模板](#创建自定义模板)
- [模板复制和分发](#模板复制和分发)

---

## 什么是 Templates

### 概念

**Templates（模板）** 是预配置的项目结构、配置文件和代码片段的集合，帮助快速启动新项目或添加功能。

### 模板类型

| 类型 | 说明 | 用途 |
|------|------|------|
| **配置模板** | settings.json 配置文件 | 快速配置权限、MCP 等 |
| **插件模板** | 完整的 Claude Code 插件 | 添加命令、Skills、Hooks |
| **项目模板** | 完整的项目起始结构 | 初始化新项目 |
| **代码模板** | 常用代码片段和模式 | 快速生成代码 |

---

## 插件系统

### 什么是插件

**插件（Plugins）** 是 Claude Code 的扩展包，可以包含：
- 自定义命令（Commands）
- Skills
- Hooks
- 配置文件

### 插件目录结构

```
.claude/
└── plugins/
    └── my-plugin/                    # 插件根目录
        ├── .claude-plugin/
        │   └── plugin.json          # 插件元数据
        ├── commands/                # 自定义命令
        │   ├── my-command.md
        │   └── help.md
        ├── skills/                  # Skills
        │   └── my-skill/
        │       └── SKILL.md
        ├── hooks/                   # Hooks
        │   ├── hooks.json
        │   ├── pretooluse.py
        │   └── posttooluse.py
        └── README.md                # 插件文档
```

### plugin.json 格式

```json
{
  "name": "my-plugin",
  "description": "插件简短描述",
  "version": "1.0.0",
  "author": "Your Name",
  "license": "MIT",
  "keywords": ["tag1", "tag2"]
}
```

### 启用插件

在 `.claude/settings.json` 中添加：

```json
{
  "plugins": [
    "my-plugin",
    "another-plugin"
  ]
}
```

---

## 使用现有模板

### 1. 使用配置模板

**场景：** 快速配置一个新项目

```bash
# 复制基础配置模板
cp examples/settings/basic-settings.json .claude/settings.json

# 或复制高级配置
cp examples/settings/advanced-settings.json .claude/settings.json
```

**基础配置模板示例：**

```json
{
  "model": "claude-sonnet-4-5",
  "permissions": {
    "allow": [
      "Bash(git *)",
      "Bash(npm *)",
      "Read(file_path:**/*)",
      "Edit(file_path:src/**/*)",
      "Write(file_path:src/**/*)"
    ],
    "deny": [
      "Bash(rm -rf /*)"
    ]
  },
  "plugins": []
}
```

### 2. 使用插件模板

**场景：** 添加代码审查功能

```bash
# 从模板库复制插件
cp -r templates/plugins/code-review .claude/plugins/

# 在 settings.json 中启用
# "plugins": ["code-review"]
```

### 3. 使用项目模板

**场景：** 初始化一个完整的项目

```bash
# 复制基础项目模板
cp -r templates/basic-project/* ./

# 或复制高级项目模板（包含完整配置）
cp -r templates/advanced-project/* ./
```

---

## 创建自定义模板

### 场景 1: 创建配置模板

**目标：** 为团队创建标准配置

```bash
# 创建模板目录
mkdir -p templates/team-settings

# 创建配置文件
cat > templates/team-settings/settings.json << 'EOF'
{
  "model": "claude-sonnet-4-5",
  "maxTokensOutput": 8096,
  "permissions": {
    "allow": [
      "Bash(git status)",
      "Bash(git diff)",
      "Bash(npm run test)",
      "Read(file_path:**/*)",
      "Edit(file_path:src/**/*)"
    ],
    "deny": [
      "Bash(rm *)",
      "Bash(git push --force)",
      "Write(file_path:*.env*)"
    ],
    "ask": [
      "Bash(npm install)",
      "Edit(file_path:package.json)"
    ]
  },
  "plugins": [
    "code-review",
    "security-guidance"
  ],
  "enabledMcpjsonServers": [
    "context7",
    "github"
  ]
}
EOF

# 创建 README
cat > templates/team-settings/README.md << 'EOF'
# 团队标准配置

## 使用方法

\`\`\`bash
cp templates/team-settings/settings.json .claude/settings.json
\`\`\`

## 配置说明

- 限制了可执行的命令
- 启用代码审查插件
- 敏感文件需要确认
EOF
```

### 场景 2: 创建插件模板

**目标：** 创建一个前端开发插件

```bash
# 创建插件结构
mkdir -p .claude/plugins/frontend-dev/{.claude-plugin,commands,skills/frontend-patterns,hooks}

# 1. 创建 plugin.json
cat > .claude/plugins/frontend-dev/.claude-plugin/plugin.json << 'EOF'
{
  "name": "frontend-dev",
  "description": "前端开发工具集",
  "version": "1.0.0",
  "author": "Your Team"
}
EOF

# 2. 创建命令
cat > .claude/plugins/frontend-dev/commands/component.md << 'EOF'
---
description: 创建新的 React 组件
allowed-tools: ["Write", "Read", "Edit"]
---

创建一个新的 React 组件，包括：
1. 组件文件（.tsx）
2. 样式文件（.module.css）
3. 类型定义（types.ts）
4. 测试文件（.test.tsx）

遵循项目的组件结构规范。
EOF

# 3. 创建 Skill
cat > .claude/plugins/frontend-dev/skills/frontend-patterns/SKILL.md << 'EOF'
---
name: frontend-patterns
description: 前端开发常用模式
---

# 前端开发模式

## 组件结构

\`\`\`
ComponentName/
├── index.tsx
├── ComponentName.tsx
├── styles.module.css
├── types.ts
└── __tests__/
    └── ComponentName.test.tsx
\`\`\`

## 命名规范

- 组件：PascalCase
- 文件：与组件同名
- 样式：module.css
EOF

# 4. 创建 Hook
cat > .claude/plugins/frontend-dev/hooks/hooks.json << 'EOF'
{
  "description": "前端开发 hooks",
  "hooks": {
    "PreToolUse": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "python3 ${CLAUDE_PLUGIN_ROOT}/hooks/check_imports.py",
            "timeout": 5
          }
        ],
        "matcher": "Edit|Write"
      }
    ]
  }
}
EOF

# 创建 hook 脚本
cat > .claude/plugins/frontend-dev/hooks/check_imports.py << 'EOF'
#!/usr/bin/env python3
import sys
import json
import re

try:
    data = json.loads(sys.stdin.read())
    new_text = data.get('new_text', '')

    # 检查是否使用了相对导入而非路径别名
    if re.search(r'from ["\']\.\.\/\.\.\/\.\.\/', new_text):
        print("⚠️ 建议使用路径别名 (@/) 而非深层相对路径")
        print("示例: import { Button } from '@/components/Button'")
        sys.exit(0)  # 警告但允许

    sys.exit(0)
except:
    sys.exit(0)
EOF

chmod +x .claude/plugins/frontend-dev/hooks/check_imports.py
```

### 场景 3: 创建完整项目模板

**目标：** 创建一个 React + TypeScript 项目模板

```bash
# 创建模板目录
mkdir -p templates/react-typescript-template/{src,public,.claude}

# 项目配置
cat > templates/react-typescript-template/package.json << 'EOF'
{
  "name": "my-react-app",
  "version": "0.1.0",
  "private": true,
  "scripts": {
    "dev": "vite",
    "build": "tsc && vite build",
    "test": "vitest",
    "lint": "eslint src --ext ts,tsx"
  },
  "dependencies": {
    "react": "^18.2.0",
    "react-dom": "^18.2.0"
  },
  "devDependencies": {
    "@types/react": "^18.2.0",
    "@types/react-dom": "^18.2.0",
    "@vitejs/plugin-react": "^4.0.0",
    "typescript": "^5.0.0",
    "vite": "^4.3.0",
    "vitest": "^0.32.0"
  }
}
EOF

# Claude 配置
cat > templates/react-typescript-template/.claude/settings.json << 'EOF'
{
  "model": "claude-sonnet-4-5",
  "permissions": {
    "allow": [
      "Bash(npm *)",
      "Bash(git *)",
      "Read(file_path:**/*)",
      "Edit(file_path:src/**/*)",
      "Write(file_path:src/**/*)"
    ]
  },
  "plugins": ["frontend-dev"]
}
EOF

# CLAUDE.md
cat > templates/react-typescript-template/CLAUDE.md << 'EOF'
# React + TypeScript 项目

## 技术栈

- React 18
- TypeScript 5
- Vite 4

## 开发命令

\`\`\`bash
npm run dev      # 开发服务器
npm run build    # 生产构建
npm run test     # 运行测试
npm run lint     # 代码检查
\`\`\`

## 项目结构

\`\`\`
src/
├── components/  # 可复用组件
├── pages/       # 页面组件
├── hooks/       # 自定义 Hooks
├── utils/       # 工具函数
└── types/       # 类型定义
\`\`\`

## 代码规范

- 使用 TypeScript，不使用 any
- 组件使用函数式组件 + Hooks
- 导入使用路径别名 @/
EOF

# 创建 README
cat > templates/react-typescript-template/README.md << 'EOF'
# React + TypeScript 模板

## 使用此模板

\`\`\`bash
# 复制模板到新项目
cp -r templates/react-typescript-template my-new-project
cd my-new-project

# 安装依赖
npm install

# 启动开发服务器
npm run dev
\`\`\`

## 包含内容

- ✅ React 18 + TypeScript 5
- ✅ Vite 构建工具
- ✅ 基础项目结构
- ✅ Claude Code 配置
- ✅ 前端开发插件
EOF
```

---

## 模板复制和分发

### 方法 1: 本地文件复制

**适用于：** 个人项目或小团队

```bash
# 复制整个插件
cp -r .claude/plugins/my-plugin /path/to/template-library/

# 复制配置
cp .claude/settings.json templates/my-config.json

# 复制项目模板
cp -r .claude templates/project-template/
```

### 方法 2: Git 仓库分发

**适用于：** 团队协作

```bash
# 创建模板仓库
mkdir claude-code-templates
cd claude-code-templates

# 创建结构
mkdir -p {plugins,settings,projects}

# 添加插件
cp -r /path/to/plugin plugins/my-plugin

# 创建 README
cat > README.md << 'EOF'
# Claude Code 模板库

## 使用方法

### 插件
\`\`\`bash
cp -r plugins/my-plugin /your/project/.claude/plugins/
\`\`\`

### 配置
\`\`\`bash
cp settings/team-config.json /your/project/.claude/settings.json
\`\`\`
EOF

# 提交到 Git
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/your/templates
git push -u origin main
```

**团队成员使用：**

```bash
# 克隆模板库
git clone https://github.com/your/templates claude-templates

# 使用插件
cp -r claude-templates/plugins/code-review .claude/plugins/

# 使用配置
cp claude-templates/settings/team-config.json .claude/settings.json
```

### 方法 3: NPM 包分发

**适用于：** 公开分享或企业内部

```bash
# 创建 NPM 包结构
mkdir my-claude-plugin
cd my-claude-plugin

# 创建 package.json
cat > package.json << 'EOF'
{
  "name": "@mycompany/claude-plugin",
  "version": "1.0.0",
  "description": "Claude Code plugin for our team",
  "main": "index.js",
  "files": [
    "plugin/**/*",
    "install.js"
  ]
}
EOF

# 创建安装脚本
cat > install.js << 'EOF'
#!/usr/bin/env node
const fs = require('fs');
const path = require('path');

const pluginSource = path.join(__dirname, 'plugin');
const pluginDest = path.join(process.cwd(), '.claude/plugins/my-plugin');

fs.cpSync(pluginSource, pluginDest, { recursive: true });
console.log('✅ Plugin installed to .claude/plugins/my-plugin');
EOF

chmod +x install.js

# 发布
npm publish
```

**安装使用：**

```bash
# 安装插件
npm install -g @mycompany/claude-plugin

# 在项目中安装
cd /path/to/project
claude-plugin install
```

---

## 模板最佳实践

### 1. 文档完善

每个模板都应包含：
- ✅ README.md - 使用说明
- ✅ CHANGELOG.md - 版本变更
- ✅ LICENSE - 许可证
- ✅ 示例配置

### 2. 模块化设计

```
my-plugin/
├── .claude-plugin/
│   └── plugin.json        # 核心元数据
├── commands/              # 可选：仅在需要时包含
├── skills/                # 可选：仅在需要时包含
└── hooks/                 # 可选：仅在需要时包含
```

不要把所有东西都塞进一个插件。

### 3. 版本管理

在 `plugin.json` 中使用语义化版本：

```json
{
  "version": "1.0.0"  // Major.Minor.Patch
}
```

- Major: 破坏性变更
- Minor: 新功能（向后兼容）
- Patch: Bug 修复

### 4. 默认值安全

```json
{
  "permissions": {
    "allow": [
      // 只包含明确安全的操作
      "Bash(git status)",
      "Read(file_path:**/*)"
    ],
    "deny": [
      // 明确禁止危险操作
      "Bash(rm -rf /*)"
    ],
    "ask": [
      // 不确定的操作要求确认
      "Bash(git push)"
    ]
  }
}
```

### 5. 可配置性

提供配置选项而非硬编码：

```markdown
# 在 README 中说明如何自定义

## 自定义配置

修改 `.claude/plugins/my-plugin/config.json`:

\`\`\`json
{
  "maxFileSize": 1000,
  "allowedExtensions": [".js", ".ts", ".jsx", ".tsx"]
}
\`\`\`
```

---

## 模板示例库

### 基础配置模板

**文件：** `templates/settings/basic-settings.json`

```json
{
  "model": "claude-sonnet-4-5",
  "permissions": {
    "allow": [
      "Bash(git status)",
      "Bash(npm *)",
      "Read(file_path:**/*)",
      "Edit(file_path:src/**/*)"
    ]
  }
}
```

### 前端项目模板

**文件：** `templates/projects/frontend-starter/`

```
frontend-starter/
├── .claude/
│   ├── settings.json
│   └── plugins/
│       └── frontend-dev/
├── src/
├── public/
├── CLAUDE.md
└── package.json
```

### 代码审查插件模板

**文件：** `templates/plugins/code-review/`

```
code-review/
├── .claude-plugin/
│   └── plugin.json
├── commands/
│   └── review.md
└── skills/
    └── review-checklist/
        └── SKILL.md
```

---

## 下一步

- 📖 阅读 [Hooks 详解](04-Hooks详解.md)
- 🎯 查看 [模板示例](../templates/)
- 🚀 创建你的第一个插件

---

**提示**: 从简单的配置模板开始，逐步创建更复杂的插件和项目模板。分享你的模板帮助社区成长！
