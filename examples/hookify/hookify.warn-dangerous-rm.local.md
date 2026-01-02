---
name: warn-dangerous-rm
enabled: true
event: bash
pattern: rm\s+-rf
action: warn
---

⚠️ **危险的 rm -rf 命令**

你正在执行递归删除命令，请仔细确认：

**检查清单**：
- [ ] 路径是否正确？
- [ ] 是否真的要删除所有内容？
- [ ] 是否有备份？

**建议**：
- 使用完整路径而非通配符
- 考虑使用 `trash-cli` 实现可恢复删除
- 先用 `ls` 确认要删除的文件列表

**示例**：
```bash
# ✅ 更安全的方式
ls -la /path/to/dir    # 先查看
rm -rf /path/to/dir    # 使用完整路径

# ❌ 危险的方式
rm -rf *               # 通配符风险高
```
