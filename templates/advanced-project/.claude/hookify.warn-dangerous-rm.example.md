---
name: warn-dangerous-rm
enabled: true
event: bash
pattern: rm\s+-rf
action: warn
---

⚠️ **危险的 rm -rf 命令**

你正在执行递归删除命令，这将**永久删除**文件且**无法恢复**。

**执行前检查**:
- [ ] 确认路径是否正确？
- [ ] 确认要删除的内容？
- [ ] 是否有备份？
- [ ] 是否可以使用更安全的方式？

**更安全的替代方案**:

1. **使用完整路径（避免通配符）**
   ```bash
   # ✅ 推荐：明确的路径
   rm -rf /path/to/specific/directory

   # ❌ 危险：通配符可能匹配意外文件
   rm -rf tmp_*
   ```

2. **先查看要删除的内容**
   ```bash
   # 先列出要删除的文件
   ls -la /path/to/directory

   # 确认无误后再删除
   rm -rf /path/to/directory
   ```

3. **使用可恢复的删除工具**
   ```bash
   # 安装 trash-cli（Linux）或 trash（macOS）
   npm install -g trash-cli

   # 使用 trash 代替 rm（可从回收站恢复）
   trash /path/to/directory
   ```

4. **分步删除**
   ```bash
   # 先删除文件，再删除目录
   find /path -type f -delete
   rmdir /path
   ```

**特别警告**:
```bash
# 🔥 极度危险 - 永远不要运行
rm -rf /
rm -rf /*
rm -rf ~/*
```
