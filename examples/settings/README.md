# 配置示例

这个目录包含各种 Claude Code 配置示例。

## 文件说明

### basic-settings.json

基础配置，适合个人项目或初学者。

**特点**：
- 宽松的权限设置
- 无插件
- 仅启用必要的 MCP 服务器

**使用**：
```bash
cp examples/settings/basic-settings.json .claude/settings.json
```

### advanced-settings.json

高级配置，适合团队协作或企业项目。

**特点**：
- 严格的权限控制
- 启用安全和代码审查插件
- 完整的 MCP 服务器配置
- 启用扩展思考模式

**使用**：
```bash
cp examples/settings/advanced-settings.json .claude/settings.json
```

## 自定义配置

根据你的项目需求修改配置：

1. **调整权限**：在 `permissions` 中添加或移除规则
2. **添加插件**：在 `plugins` 数组中添加插件名称
3. **配置 MCP**：在 `enabledMcpjsonServers` 中启用所需服务器

## 更多资源

- [配置文件详解](../../docs/01-配置文件.md)
- [权限系统说明](../../docs/01-配置文件.md#权限系统)
