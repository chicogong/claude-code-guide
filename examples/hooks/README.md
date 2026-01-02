# Hooks 示例

这个目录包含 Hook 配置和脚本示例。

## 文件说明

### hooks.json

Hook 配置文件，定义了各个事件的 Hook。

**包含**：
- PreToolUse Hook（工具执行前）
- PostToolUse Hook（工具执行后）
- Stop Hook（停止前）

### pretooluse.py

PreToolUse Hook 脚本示例，展示：
- 如何检查危险的 Bash 命令
- 如何验证敏感文件编辑
- 如何返回不同的退出码

## 使用方法

### 方法 1: 作为插件使用

```bash
# 创建插件目录
mkdir -p .claude/plugins/my-hooks/{.claude-plugin,hooks}

# 复制配置和脚本
cp examples/hooks/hooks.json .claude/plugins/my-hooks/hooks/
cp examples/hooks/pretooluse.py .claude/plugins/my-hooks/hooks/

# 创建 plugin.json
cat > .claude/plugins/my-hooks/.claude-plugin/plugin.json << 'EOF'
{
  "name": "my-hooks",
  "description": "自定义 Hooks",
  "version": "1.0.0"
}
EOF

# 在 settings.json 中启用
# "plugins": ["my-hooks"]
```

### 方法 2: 测试 Hook 脚本

```bash
# 测试 Python hook
echo '{"tool_name":"Bash","command":"rm -rf /"}' | python3 examples/hooks/pretooluse.py
echo $?  # 查看退出码
```

## 自定义 Hook

修改 `pretooluse.py` 添加你的检查逻辑：

```python
# 添加新的检查函数
def check_my_rule(data):
    # 你的检查逻辑
    if some_condition:
        return False, "错误消息"
    return True, ""

# 在 main() 中调用
allowed, message = check_my_rule(data)
if not allowed:
    print(message)
    sys.exit(2)
```

## 更多资源

- [Hooks 详解](../../docs/04-Hooks详解.md)
- [Hook 脚本编写](../../docs/04-Hooks详解.md#编写-hook-脚本)
