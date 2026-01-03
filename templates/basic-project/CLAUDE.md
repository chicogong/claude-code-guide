# 项目名称

请修改此文件以适配你的项目。

## 项目概述

[2-3 句话描述这个项目是做什么的]

示例：
这是一个使用 React 和 TypeScript 构建的任务管理应用。用户可以创建、编辑和删除任务，支持标签分类和优先级设置。

## 技术栈

请列出你使用的主要技术：

- **前端**: React 18, TypeScript 5
- **构建工具**: Vite 4
- **样式**: TailwindCSS 3
- **状态管理**: Zustand
- **路由**: React Router 6

## 项目结构

```
src/
├── components/     # 可复用 UI 组件
├── pages/          # 页面组件
├── hooks/          # 自定义 React Hooks
├── utils/          # 工具函数
├── services/       # API 调用和数据服务
├── types/          # TypeScript 类型定义
└── styles/         # 全局样式
```

## 开发命令

```bash
npm install         # 安装依赖
npm run dev         # 启动开发服务器
npm run build       # 构建生产版本
npm run test        # 运行测试
npm run lint        # 代码检查
```

## 代码规范

### 命名规范

- **组件**: PascalCase (例如: `UserProfile.tsx`)
- **函数/变量**: camelCase (例如: `getUserData`)
- **常量**: UPPER_SNAKE_CASE (例如: `API_BASE_URL`)
- **文件**: 与内容对应（组件用 PascalCase，其他用 camelCase）

### 导入顺序

```typescript
// 1. React 和第三方库
import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';

// 2. 内部组件
import { Button } from '@/components/Button';

// 3. Hooks 和工具
import { useAuth } from '@/hooks/useAuth';

// 4. 类型定义
import type { User } from '@/types/user';

// 5. 样式
import styles from './Component.module.css';
```

### 组件结构

```typescript
export const ComponentName: React.FC<Props> = ({ prop1, prop2 }) => {
  // 1. Hooks
  const [state, setState] = useState('');

  // 2. 事件处理
  const handleClick = () => {
    // ...
  };

  // 3. 渲染
  return (
    <div>
      {/* ... */}
    </div>
  );
};
```

## 常见注意事项

### ⚠️ 必须遵守

- 所有组件必须有 TypeScript 类型
- 禁止使用 `any` 类型
- 使用路径别名 `@/` 而非相对路径
- 提交前运行 lint 和测试

### ⚠️ 不要做

- ❌ 不要在渲染中修改 state
- ❌ 不要忘记 useEffect 依赖项
- ❌ 不要硬编码 API URL（使用环境变量）
- ❌ 不要提交 console.log

## 环境配置

创建 `.env` 文件（不要提交到 Git）：

```bash
VITE_API_BASE_URL=http://localhost:3000
VITE_APP_NAME=MyApp
```

## Git 提交规范

使用 Conventional Commits 格式：

```
feat: 添加用户登录功能
fix: 修复头像显示错误
docs: 更新 README
style: 格式化代码
refactor: 重构用户模块
test: 添加登录测试
chore: 升级依赖版本
```

## 测试要求

- 新功能必须包含单元测试
- 测试覆盖率目标: 80%
- 测试文件命名: `*.test.tsx` 或 `*.spec.tsx`

---

**提示**: 根据项目实际情况修改此文件。保持简洁，只包含 Claude 需要知道的关键信息。
