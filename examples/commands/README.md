# Commands 示例

这个目录包含可直接使用的自定义命令（Slash Commands）。

## 什么是 Commands

Commands 是可以通过 `/command-name` 调用的预定义任务。它们：
- 使用 Markdown 格式
- 支持参数（通过 `$ARGUMENTS`）
- 自动被 Claude 发现和使用

## 使用方法

### 1. 复制到项目

```bash
# 复制单个命令
cp examples/commands/security-review.md .claude/commands/

# 复制所有命令
cp -r examples/commands/* .claude/commands/
```

### 2. 使用命令

```bash
# 方式 1: 直接调用
/security-review src/auth/login.ts

# 方式 2: 在对话中使用
User: 请对 src/api/users.ts 进行安全审查
Claude: [自动使用 security-review 命令]
```

## 文件说明

### security-review.md

全面的安全审查命令。

**检查项**:
- OWASP Top 10 漏洞
- 硬编码密钥
- 输入验证
- SQL 注入
- XSS 漏洞

**使用**:
```
/security-review src/auth/*.ts
```

### code-review.md

代码质量审查命令。

**检查项**:
- 代码质量和可读性
- 最佳实践
- 性能优化
- 测试覆盖
- 文档完整性

**使用**:
```
/code-review src/components/UserProfile.tsx
```

## 创建自定义命令

```markdown
# 命令标题

简短描述命令的用途。

---

## 任务

对以下内容执行 XXX：

$ARGUMENTS

## 步骤

1. 步骤 1
2. 步骤 2
3. 步骤 3

## 输出要求

- 要求 1
- 要求 2
```

## 命令最佳实践

### DO (推荐)

- ✅ 清晰的任务说明
- ✅ 结构化的输出格式
- ✅ 具体的检查清单
- ✅ 使用 `$ARGUMENTS` 接收参数

### DON'T (避免)

- ❌ 过于模糊的指令
- ❌ 缺少输出格式说明
- ❌ 命令名包含空格
- ❌ 文件扩展名不是 .md

## 高级用法

### 组合命令

```bash
# 先审查代码，再进行安全检查
/code-review src/api/users.ts
/security-review src/api/users.ts
```

### 条件执行

```markdown
## 任务

如果文件是 TypeScript：
- 检查类型定义

如果文件是 Python：
- 检查类型提示
```

## 更多资源

- [配置文件详解](../../docs/01-配置文件.md)
- [完整示例](../../docs/05-完整示例.md)
- [最佳实践](../../docs/07-最佳实践.md)
