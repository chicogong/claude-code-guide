# Hookify 规则示例

这个目录包含 Hookify 规则示例文件。

## 文件说明

### hookify.warn-dangerous-rm.local.md

警告危险的 `rm -rf` 命令。

**特点**：
- 使用 `warn` 动作（警告但允许）
- 匹配 bash 事件
- 提供详细的安全建议

### hookify.block-env-commit.local.md

阻止提交 .env 文件到 Git。

**特点**：
- 使用 `block` 动作（完全阻止）
- 匹配 bash 事件
- 提供解决方案

## 使用方法

### 直接使用

```bash
# 复制到项目根目录的 .claude 目录
cp examples/hookify/*.md .claude/
```

### 自定义规则

创建新的 hookify 规则：

```bash
# 创建新规则文件
cat > .claude/hookify.my-rule.local.md << 'EOF'
---
name: my-rule
enabled: true
event: bash|file|stop|prompt|all
pattern: 你的正则表达式
action: warn|block
---

显示的消息内容
EOF
```

## 规则命名约定

文件命名格式：`hookify.{rule-name}.local.md`

- `rule-name` 应该描述规则的用途
- 使用 `.local.md` 后缀
- 建议不提交到 Git（添加到 .gitignore）

## 常用规则模式

### 1. 检查 Bash 命令

```markdown
---
name: check-command
enabled: true
event: bash
pattern: 命令模式
action: warn|block
---

消息内容
```

### 2. 检查文件修改

```markdown
---
name: check-file
enabled: true
event: file
conditions:
  - field: file_path
    operator: regex_match
    pattern: 文件模式
action: warn|block
---

消息内容
```

### 3. 停止前提醒

```markdown
---
name: remind-before-stop
enabled: true
event: stop
pattern: .*
action: warn
---

停止前的检查清单
```

## 更多资源

- [Hookify 规则系统](../../docs/04-Hooks详解.md#hookify-规则系统)
- [实战示例](../../docs/04-Hooks详解.md#实战示例)
