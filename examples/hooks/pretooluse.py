#!/usr/bin/env python3
"""
示例 PreToolUse Hook

这个 hook 在工具执行前运行，用于验证操作的安全性。
"""

import sys
import json
import re


def check_dangerous_bash_commands(command: str) -> tuple[bool, str]:
    """检查危险的 Bash 命令"""
    dangerous_patterns = [
        (r'rm\s+-rf\s+/', '禁止删除根目录'),
        (r':(){ :|:& };:', 'Fork bomb 攻击'),
        (r'sudo\s+rm', '禁止使用 sudo rm'),
    ]

    for pattern, message in dangerous_patterns:
        if re.search(pattern, command):
            return False, f"🚫 {message}\n命令: {command}"

    return True, ""


def check_sensitive_files(file_path: str) -> tuple[bool, str]:
    """检查敏感文件"""
    sensitive_files = [
        '.env',
        '.env.production',
        'credentials.json',
        'id_rsa',
    ]

    for sensitive in sensitive_files:
        if sensitive in file_path:
            return True, f"⚠️ 警告：你正在编辑敏感文件 {file_path}\n请确保不要提交到版本控制"

    return True, ""


def main():
    try:
        # 读取 stdin 数据
        data = json.loads(sys.stdin.read())

        tool_name = data.get('tool_name', '')
        command = data.get('command', '')
        file_path = data.get('file_path', '')

        # 检查 Bash 命令
        if tool_name == 'Bash':
            allowed, message = check_dangerous_bash_commands(command)
            if not allowed:
                print(message)
                sys.exit(2)  # 阻止执行

        # 检查文件编辑
        elif tool_name in ['Edit', 'Write']:
            allowed, message = check_sensitive_files(file_path)
            if message:
                print(message)
                # 警告但允许执行
                sys.exit(0)

        # 允许执行
        sys.exit(0)

    except Exception as e:
        # 出错时默认允许
        print(f"⚠️ Hook 执行错误: {str(e)}", file=sys.stderr)
        sys.exit(0)


if __name__ == '__main__':
    main()
