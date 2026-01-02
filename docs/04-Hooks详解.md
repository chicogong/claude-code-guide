# Hooks 详解

## 📋 目录

- [什么是 Hooks](#什么是-hooks)
- [Hook 事件类型](#hook-事件类型)
- [Hook 配置](#hook-配置)
- [编写 Hook 脚本](#编写-hook-脚本)
- [Hookify 规则系统](#hookify-规则系统)
- [实战示例](#实战示例)

---

## 什么是 Hooks

### 概念

**Hooks** 是在 Claude Code 生命周期特定时刻自动执行的脚本或命令，用于：
- ✅ 验证操作合法性
- ✅ 自动化工作流程
- ✅ 执行策略和规范
- ✅ 记录日志和指标
- ✅ 警告或阻止危险操作

### Hooks vs Skills 的区别

| Hooks | Skills |
|-------|--------|
| **执行时机**：自动在工具调用时 | **执行时机**：Claude 决定何时参考 |
| **用途**：验证、阻止、自动化 | **用途**：指导、教学、规范 |
| **格式**：JSON 配置 + 脚本 | **格式**：Markdown 文档 |
| **返回**：退出码（允许/阻止） | **返回**：无（仅提供指导） |

### 工作流程

```
Claude 要执行工具 (Bash, Edit, Write...)
    ↓
触发 PreToolUse Hook
    ↓
Hook 脚本执行
    ↓
返回退出码:
    • 0 = 继续
    • 2 = 阻止并显示消息
    • 其他 = 错误
    ↓
如果允许，执行工具
    ↓
触发 PostToolUse Hook
    ↓
完成
```

---

## Hook 事件类型

### 1. PreToolUse

**触发时机**：在任何工具执行**之前**

**用途：**
- 验证操作合法性
- 检查文件内容
- 阻止危险命令
- 警告潜在问题

**接收数据：**
```json
{
  "tool_name": "Bash",
  "command": "rm -rf /tmp/test",
  "file_path": "",
  "old_text": "",
  "new_text": ""
}
```

### 2. PostToolUse

**触发时机**：在工具执行**之后**

**用途：**
- 记录操作日志
- 收集指标数据
- 触发后续操作
- 验证执行结果

**接收数据：**
```json
{
  "tool_name": "Edit",
  "file_path": "/path/to/file.ts",
  "old_text": "原内容",
  "new_text": "新内容",
  "result": "success"
}
```

### 3. Stop

**触发时机**：当 Claude 准备停止工作时

**用途：**
- 检查工作完成度
- 提醒待办事项
- 生成总结报告

**接收数据：**
```json
{
  "reason": "task_completed",
  "summary": "已完成所有任务"
}
```

### 4. UserPromptSubmit

**触发时机**：用户提交新提示时

**用途：**
- 预处理用户输入
- 添加上下文信息
- 记录用户请求

**接收数据：**
```json
{
  "user_prompt": "用户输入的内容",
  "timestamp": "2024-01-01T00:00:00Z"
}
```

---

## Hook 配置

### hooks.json 结构

**文件位置**：`.claude/plugins/{plugin-name}/hooks/hooks.json`

**基本格式：**

```json
{
  "description": "Hook 插件描述",
  "hooks": {
    "PreToolUse": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "python3 ${CLAUDE_PLUGIN_ROOT}/hooks/pretooluse.py",
            "timeout": 10
          }
        ],
        "matcher": "Bash|Edit|Write"
      }
    ],
    "PostToolUse": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "python3 ${CLAUDE_PLUGIN_ROOT}/hooks/posttooluse.py",
            "timeout": 10
          }
        ]
      }
    ],
    "Stop": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "python3 ${CLAUDE_PLUGIN_ROOT}/hooks/stop.py",
            "timeout": 10
          }
        ]
      }
    ],
    "UserPromptSubmit": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "python3 ${CLAUDE_PLUGIN_ROOT}/hooks/userpromptsubmit.py",
            "timeout": 10
          }
        ]
      }
    ]
  }
}
```

### 字段说明

| 字段 | 说明 | 示例 |
|------|------|------|
| `type` | Hook 类型 | `"command"` |
| `command` | 要执行的命令 | `"python3 script.py"` |
| `timeout` | 超时时间（秒） | `10` |
| `matcher` | 工具名称匹配模式 | `"Bash\|Edit\|Write"` |

### Matcher 模式

**匹配特定工具：**
```json
{
  "matcher": "Bash"           // 仅匹配 Bash 工具
}
```

**匹配多个工具：**
```json
{
  "matcher": "Edit|Write|MultiEdit"  // 匹配任一工具
}
```

**匹配所有工具：**
```json
{
  "matcher": "*"              // 或省略 matcher 字段
}
```

### 环境变量

Hook 脚本可使用的环境变量：

| 变量 | 说明 | 示例值 |
|------|------|--------|
| `CLAUDE_PLUGIN_ROOT` | 插件根目录 | `/path/.claude/plugins/my-plugin` |
| `CLAUDE_PROJECT_ROOT` | 项目根目录 | `/path/to/project` |

**使用示例：**
```json
{
  "command": "python3 ${CLAUDE_PLUGIN_ROOT}/hooks/check.py"
}
```

---

## 编写 Hook 脚本

### 退出码规范

| 退出码 | 含义 | Claude 行为 |
|--------|------|-------------|
| `0` | 成功/允许 | 继续执行工具 |
| `2` | 阻止并显示消息 | **阻止**工具执行，向 Claude 显示输出 |
| `1, 3-255` | 错误 | 阻止工具执行，显示错误信息 |

### Python Hook 模板

```python
#!/usr/bin/env python3
import sys
import json
import re

def main():
    try:
        # 1. 读取 stdin 数据
        data = json.loads(sys.stdin.read())

        # 2. 提取相关字段
        tool_name = data.get('tool_name', '')
        command = data.get('command', '')
        file_path = data.get('file_path', '')
        new_text = data.get('new_text', '')

        # 3. 执行检查逻辑
        if tool_name == 'Bash':
            # 检查 Bash 命令
            if re.search(r'rm\s+-rf\s+/', command):
                print("🚫 危险操作：禁止 rm -rf / 命令")
                print("这会删除整个文件系统！")
                sys.exit(2)  # 阻止执行

        elif tool_name in ['Edit', 'Write']:
            # 检查文件编辑
            if '.env' in file_path:
                print("⚠️ 警告：你正在编辑 .env 文件")
                print("请确保不要提交敏感信息到 Git")
                sys.exit(0)  # 警告但允许

            # 检查代码内容
            if 'console.log' in new_text:
                print("💡 提示：代码中包含 console.log")
                print("提交前记得清理调试代码")
                sys.exit(0)  # 提示但允许

        # 4. 允许执行
        sys.exit(0)

    except Exception as e:
        # 错误处理
        print(f"❌ Hook 执行错误: {str(e)}", file=sys.stderr)
        sys.exit(1)  # 错误，阻止执行

if __name__ == '__main__':
    main()
```

### Bash Hook 模板

```bash
#!/bin/bash

# 读取 JSON 数据
data=$(cat)

# 提取字段（使用 jq）
tool_name=$(echo "$data" | jq -r '.tool_name // ""')
command=$(echo "$data" | jq -r '.command // ""')

# 检查逻辑
if [[ "$tool_name" == "Bash" ]]; then
  if [[ "$command" =~ rm.*-rf ]]; then
    echo "🚫 危险：rm -rf 命令"
    exit 2  # 阻止
  fi
fi

# 允许
exit 0
```

### 常见检查模式

#### 1. 阻止危险命令

```python
# 危险命令黑名单
dangerous_patterns = [
    r'rm\s+-rf\s+/',
    r'sudo\s+rm',
    r':(){ :|:& };:',  # Fork bomb
    r'mkfs',
    r'dd\s+if=/dev/zero',
]

for pattern in dangerous_patterns:
    if re.search(pattern, command):
        print(f"🚫 检测到危险命令模式: {pattern}")
        sys.exit(2)
```

#### 2. 验证文件路径

```python
# 禁止修改的文件
protected_files = [
    '.git/config',
    'package-lock.json',
    '.env.production'
]

if any(protected in file_path for protected in protected_files):
    print(f"🚫 禁止修改受保护文件: {file_path}")
    sys.exit(2)
```

#### 3. 代码质量检查

```python
# 检查代码问题
issues = []

if 'eval(' in new_text:
    issues.append("避免使用 eval()")

if 'innerHTML =' in new_text:
    issues.append("避免使用 innerHTML（XSS 风险）")

if re.search(r'password\s*=\s*["\'].+["\']', new_text):
    issues.append("不要硬编码密码")

if issues:
    print("⚠️ 代码质量问题：")
    for issue in issues:
        print(f"  • {issue}")
    sys.exit(2)  # 阻止提交
```

#### 4. Git 提交验证

```python
# 确保不提交敏感文件
sensitive_patterns = [
    r'\.env',
    r'\.key$',
    r'credentials',
    r'id_rsa',
]

if tool_name == 'Bash' and 'git add' in command:
    for pattern in sensitive_patterns:
        if re.search(pattern, command):
            print(f"🚫 不要提交敏感文件: {pattern}")
            sys.exit(2)
```

---

## Hookify 规则系统

### 什么是 Hookify

**Hookify** 是一个简化的 Hook 系统，使用 Markdown 文件定义规则，无需编写脚本。

### 规则文件格式

**文件命名**：`.claude/hookify.{rule-name}.local.md`

**基本结构：**

```markdown
---
name: rule-identifier
enabled: true
event: bash|file|stop|prompt|all
pattern: regex-pattern
action: warn|block
---

显示给 Claude 的消息内容
```

### 字段说明

| 字段 | 说明 | 可选值 |
|------|------|--------|
| `name` | 规则唯一标识 | 任意字符串 |
| `enabled` | 是否启用 | `true`, `false` |
| `event` | 触发事件类型 | `bash`, `file`, `stop`, `prompt`, `all` |
| `pattern` | 匹配正则表达式 | 任意正则 |
| `action` | 执行动作 | `warn`, `block` |

### Event 类型

| Event | 匹配对象 | 使用场景 |
|-------|----------|----------|
| `bash` | Bash 命令 | 检查命令安全性 |
| `file` | 文件路径和内容 | 验证文件修改 |
| `stop` | 停止事件 | 检查任务完成度 |
| `prompt` | 用户输入 | 预处理用户请求 |
| `all` | 所有事件 | 通用规则 |

### 高级条件匹配

使用 `conditions` 字段进行更精确的匹配：

```yaml
---
name: advanced-rule
enabled: true
event: file
conditions:
  - field: file_path
    operator: regex_match
    pattern: \.tsx?$
  - field: new_text
    operator: regex_match
    pattern: console\.log
action: warn
---

⚠️ TypeScript 文件中包含 console.log
提交前记得清理调试代码。
```

### 条件运算符

| 运算符 | 说明 | 示例 |
|--------|------|------|
| `regex_match` | 正则匹配 | `pattern: \.tsx?$` |
| `contains` | 包含字符串 | `pattern: password` |
| `equals` | 精确匹配 | `pattern: .env` |
| `not_contains` | 不包含 | `pattern: test` |

### 实战示例

#### 示例 1: 警告危险的 rm 命令

```markdown
---
name: warn-dangerous-rm
enabled: true
event: bash
pattern: rm\s+-rf
action: warn
---

⚠️ **危险的 rm -rf 命令**

你正在执行递归删除命令，请确认：

- ✅ 路径是否正确
- ✅ 是否需要删除所有内容
- ✅ 是否有备份

**建议**：
- 使用 `rm -rf <具体路径>` 而非通配符
- 或使用 `trash-cli` 可恢复删除
```

#### 示例 2: 阻止提交 .env 文件

```markdown
---
name: block-env-commit
enabled: true
event: bash
pattern: git\s+add.*\.env
action: block
---

🚫 **禁止提交 .env 文件**

.env 文件包含敏感配置，不应提交到 Git。

**解决方案**：
1. 将 .env 添加到 .gitignore
2. 使用 .env.example 作为模板
3. 在文档中说明如何配置环境变量
```

#### 示例 3: TypeScript 文件中的 console.log

```markdown
---
name: warn-console-log
enabled: true
event: file
conditions:
  - field: file_path
    operator: regex_match
    pattern: \.tsx?$
  - field: new_text
    operator: regex_match
    pattern: console\.log
action: warn
---

💡 **提示：发现 console.log**

TypeScript 文件中包含 console.log 调试代码。

**提交前**：
- [ ] 移除或注释调试代码
- [ ] 或使用 logger 库替代
- [ ] 或添加 /* eslint-disable-next-line */ 注释
```

#### 示例 4: 检查测试是否运行

```markdown
---
name: remind-run-tests
enabled: true
event: stop
pattern: .*
action: warn
---

🧪 **提交前检查清单**

在停止前，请确认：

- [ ] 运行了所有测试
- [ ] 所有测试都通过
- [ ] 运行了 lint 检查
- [ ] 更新了相关文档

**快速命令**：
\`\`\`bash
npm run test
npm run lint
\`\`\`
```

#### 示例 5: 检测硬编码密码

```markdown
---
name: block-hardcoded-secrets
enabled: true
event: file
conditions:
  - field: new_text
    operator: regex_match
    pattern: (password|secret|api[_-]?key)\s*=\s*["'][^"']{8,}["']
action: block
---

🚫 **检测到硬编码密钥**

代码中不应包含硬编码的密码、密钥或 token。

**正确做法**：
1. 使用环境变量
   \`\`\`typescript
   const apiKey = process.env.API_KEY;
   \`\`\`

2. 使用配置文件（不提交）
   \`\`\`typescript
   import config from './config.local';
   \`\`\`

3. 使用密钥管理服务
   - AWS Secrets Manager
   - HashiCorp Vault
   - Azure Key Vault
```

---

## Hooks 调试

### 查看 Hook 输出

Hook 的 stdout 输出会显示给 Claude，stderr 输出会记录到日志。

### 测试 Hook 脚本

```bash
# 手动测试 Python hook
echo '{"tool_name":"Bash","command":"rm -rf /"}' | python3 hooks/pretooluse.py
echo $?  # 查看退出码
```

### 临时禁用 Hook

```markdown
---
name: my-rule
enabled: false  # 禁用规则
...
---
```

或移除插件：
```json
{
  "plugins": [
    // "my-hook-plugin"  // 注释掉
  ]
}
```

### Hook 执行顺序

如果有多个 hooks 匹配同一事件：
1. 按插件在 `settings.json` 中的顺序执行
2. 同一插件内按 `hooks.json` 中的顺序执行
3. 任一 hook 返回非 0 退出码则停止

---

## Hooks 最佳实践

### 1. 性能考虑

- ✅ Hook 脚本应快速执行（< 1 秒）
- ✅ 使用 `timeout` 防止卡死
- ❌ 避免网络请求或重型计算

### 2. 错误处理

```python
try:
    # Hook 逻辑
    check_dangerous_command(command)
except Exception as e:
    # 出错时默认允许（宽松策略）
    print(f"⚠️ Hook 错误: {e}")
    sys.exit(0)  # 或 sys.exit(1) 阻止
```

### 3. 清晰的消息

```python
# ❌ 不好
print("Error")

# ✅ 好
print("🚫 禁止删除生产数据库")
print("")
print("这个操作会删除生产环境的数据！")
print("如果确实需要，请:")
print("  1. 先备份数据")
print("  2. 使用 --force 参数明确确认")
```

### 4. 分层策略

```
严重错误 → block（阻止）
潜在问题 → warn（警告）
最佳实践 → info（提示）
```

### 5. 可配置规则

```python
# 读取配置文件
import os
config_path = os.path.join(
    os.environ.get('CLAUDE_PLUGIN_ROOT'),
    'config.json'
)
with open(config_path) as f:
    config = json.load(f)

if config.get('strict_mode'):
    # 严格模式
    pass
```

---

## 下一步

- 📖 阅读 [完整示例](05-完整示例.md)
- 🎯 查看 [Hook 示例文件](../examples/hooks/)
- 🚀 创建你的第一个 Hook

---

**提示**: Hooks 是强大的工具，但不要过度使用。从几个关键规则开始，根据需要逐步增加！
