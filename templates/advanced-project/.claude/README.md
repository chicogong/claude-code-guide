# Claude Code 配置目录

这个目录包含 Claude Code 的所有配置文件。

## 📁 文件说明

### settings.json
主配置文件，包含：
- 模型选择（claude-sonnet-4-5）
- 严格的权限配置
- 插件列表
- MCP 服务器配置

### commands/
自定义命令目录：
- `code-review.md` - 代码质量审查命令
- `security-review.md` - 安全漏洞扫描命令

使用：`/code-review src/api/users.ts`

### skills/
Skills 定义目录：
- `code-standards/` - 代码规范和最佳实践
- `security-checklist/` - 安全检查清单（OWASP Top 10）

Claude 会在相关任务时自动引用这些 Skills。

### hookify.*.example.md
Hookify 规则示例文件。

**使用方法**：

```bash
# 1. 复制示例文件并重命名为 .local.md
cp hookify.block-env.example.md hookify.block-env.local.md
cp hookify.warn-dangerous-rm.example.md hookify.warn-dangerous-rm.local.md
cp hookify.detect-secrets.example.md hookify.detect-secrets.local.md
cp hookify.sql-injection.example.md hookify.sql-injection.local.md

# 2. 根据需要修改规则
# .local.md 文件不会被提交到 Git（已在 .gitignore 中）
```

**规则说明**：

| 文件 | 动作 | 用途 |
|------|------|------|
| `block-env` | block | 阻止提交 .env 文件到 Git |
| `warn-dangerous-rm` | warn | 警告危险的 rm -rf 命令 |
| `detect-secrets` | block | 检测硬编码的密钥和密码 |
| `sql-injection` | block | 检测 SQL 注入风险 |

## 🔧 自定义配置

### 添加新 Skill

```bash
# 1. 创建目录
mkdir -p .claude/skills/my-skill

# 2. 创建 SKILL.md
cat > .claude/skills/my-skill/SKILL.md << 'EOF'
---
name: my-skill
description: Skill 用途描述
---

# Skill 内容
...
EOF
```

### 添加新 Command

```bash
cat > .claude/commands/my-command.md << 'EOF'
# My Command

执行以下任务：

$ARGUMENTS

## 步骤
1. ...
2. ...
EOF
```

### 添加新 Hookify 规则

```bash
cat > .claude/hookify.my-rule.local.md << 'EOF'
---
name: my-rule
enabled: true
event: bash   # bash, file, stop, prompt
pattern: 正则表达式
action: warn  # warn or block
---

提示消息内容
EOF
```

## 📚 更多信息

参考项目文档：
- [配置文件详解](../../../docs/01-配置文件.md)
- [Skills 使用指南](../../../docs/02-Skills使用指南.md)
- [Hooks 详解](../../../docs/04-Hooks详解.md)
- [最佳实践](../../../docs/07-最佳实践.md)
