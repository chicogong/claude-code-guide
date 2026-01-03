# [项目名称] - 请修改

完整的项目文档，供 Claude Code 参考。

## 项目概述

[详细描述项目的目的、核心功能和业务价值]

示例：
这是一个企业级的任务管理和协作平台。支持团队项目管理、任务分配、进度跟踪、文件共享和实时协作。集成了Slack通知、GitHub Issues 同步和日历功能。

## 技术栈

### 后端
- **框架**: Node.js 18+ with Express 4.18
- **语言**: TypeScript 5.2
- **数据库**: PostgreSQL 15 (主数据库), Redis 7 (缓存)
- **ORM**: TypeORM 0.3
- **认证**: JWT + Passport.js
- **API**: REST + GraphQL (Apollo Server)

### 前端
- **框架**: React 18.2 with TypeScript
- **构建**: Vite 4.5
- **状态管理**: Zustand 4.4
- **UI 库**: TailwindCSS 3.3 + Headless UI
- **路由**: React Router 6.18
- **表单**: React Hook Form + Zod
- **数据获取**: React Query (TanStack Query)

### DevOps & 工具
- **CI/CD**: GitHub Actions
- **容器**: Docker + Docker Compose
- **测试**: Jest (单元) + Playwright (E2E)
- **Lint**: ESLint + Prettier
- **类型检查**: TypeScript strict mode
- **包管理**: npm workspaces (monorepo)

## 项目结构

```
project-root/
├── packages/
│   ├── api/                    # 后端 API 服务
│   │   ├── src/
│   │   │   ├── controllers/   # 控制器层
│   │   │   ├── services/      # 业务逻辑层
│   │   │   ├── models/        # 数据模型
│   │   │   ├── middleware/    # 中间件
│   │   │   ├── routes/        # 路由定义
│   │   │   ├── utils/         # 工具函数
│   │   │   └── types/         # TypeScript 类型
│   │   ├── tests/             # API 测试
│   │   └── migrations/        # 数据库迁移
│   │
│   ├── web/                   # 前端 Web 应用
│   │   ├── src/
│   │   │   ├── components/   # 可复用组件
│   │   │   ├── pages/        # 页面组件
│   │   │   ├── hooks/        # 自定义 Hooks
│   │   │   ├── store/        # 状态管理
│   │   │   ├── services/     # API 调用
│   │   │   ├── utils/        # 工具函数
│   │   │   └── types/        # TypeScript 类型
│   │   └── tests/            # 前端测试
│   │
│   └── shared/               # 共享代码
│       ├── types/            # 共享类型定义
│       ├── utils/            # 共享工具函数
│       └── constants/        # 共享常量
│
├── .github/                  # GitHub 配置
│   └── workflows/            # CI/CD 流程
├── docker/                   # Docker 配置
├── scripts/                  # 构建和部署脚本
└── docs/                     # 项目文档
```

## 开发命令

### 后端 (packages/api)
```bash
npm run dev              # 启动开发服务器 (热重载)
npm run build            # 构建生产版本
npm run test             # 运行单元测试
npm run test:e2e         # 运行 E2E 测试
npm run lint             # ESLint 检查
npm run type-check       # TypeScript 类型检查
npm run migration:run    # 运行数据库迁移
npm run migration:revert # 回滚最后一次迁移
npm run seed             # 填充测试数据
```

### 前端 (packages/web)
```bash
npm run dev              # 启动开发服务器 (localhost:5173)
npm run build            # 构建生产版本
npm run preview          # 预览生产构建
npm run test             # 运行单元测试
npm run test:ui          # 运行测试 UI
npm run lint             # ESLint 检查
npm run type-check       # TypeScript 类型检查
```

### Monorepo 根目录
```bash
npm install              # 安装所有依赖
npm run build:all        # 构建所有包
npm run test:all         # 运行所有测试
npm run lint:all         # 检查所有包
npm run clean            # 清理所有构建产物
```

### Docker
```bash
docker-compose up        # 启动所有服务
docker-compose down      # 停止所有服务
docker-compose logs -f   # 查看日志
```

## 代码规范

### 通用规范

**命名约定**:
- **文件/目录**: kebab-case (`user-profile.ts`, `api-client/`)
- **组件**: PascalCase (`UserProfile.tsx`, `TaskCard.tsx`)
- **函数/变量**: camelCase (`getUserData`, `isLoading`)
- **类型/接口**: PascalCase (`User`, `ApiResponse`)
- **常量**: UPPER_SNAKE_CASE (`API_BASE_URL`, `MAX_RETRY_COUNT`)
- **枚举**: PascalCase, 成员 UPPER_SNAKE_CASE

**导入顺序** (使用 import 排序插件):
```typescript
// 1. Node.js 内置模块
import fs from 'fs';
import path from 'path';

// 2. 第三方库
import express from 'express';
import { z } from 'zod';

// 3. 内部模块（绝对路径）
import { UserService } from '@/services/UserService';
import { validateRequest } from '@/middleware/validation';

// 4. 相对导入
import { helper } from './utils/helper';

// 5. 类型导入（单独分组）
import type { User, ApiResponse } from '@/types';

// 6. 样式
import './styles.css';
```

### TypeScript 规范

**必须遵守**:
- ✅ 启用 `strict` 模式
- ✅ 禁止使用 `any`（使用 `unknown` 或正确的类型）
- ✅ 所有函数必须有返回类型注解
- ✅ 所有 React 组件 props 必须有类型定义
- ✅ 使用 `interface` 定义对象形状，`type` 用于联合类型和工具类型

**类型定义示例**:
```typescript
// ✅ 正确
interface User {
  id: string;
  name: string;
  email: string;
  role: UserRole;
}

type UserRole = 'admin' | 'user' | 'guest';

function getUser(id: string): Promise<User> {
  // ...
}

// ❌ 错误
function getUser(id) {  // 缺少类型
  // ...
}

const user: any = {};  // 禁止使用 any
```

### React 组件规范

**组件结构**:
```typescript
import React from 'react';
import { useQuery } from '@tanstack/react-query';
import type { User } from '@/types/user';

interface UserProfileProps {
  userId: string;
  onUpdate?: (user: User) => void;
}

export const UserProfile: React.FC<UserProfileProps> = ({
  userId,
  onUpdate
}) => {
  // 1. Hooks (按顺序：useState, useEffect, 自定义 hooks)
  const [isEditing, setIsEditing] = React.useState(false);
  const { data: user, isLoading } = useQuery(['user', userId], () =>
    fetchUser(userId)
  );

  // 2. 事件处理函数
  const handleEdit = () => {
    setIsEditing(true);
  };

  const handleSave = async (data: Partial<User>) => {
    await updateUser(userId, data);
    onUpdate?.(data as User);
    setIsEditing(false);
  };

  // 3. 提前返回（加载、错误状态）
  if (isLoading) return <LoadingSpinner />;
  if (!user) return <NotFound />;

  // 4. 主渲染
  return (
    <div className="user-profile">
      {/* ... */}
    </div>
  );
};
```

### API 设计规范

**RESTful 路由**:
```
GET    /api/users           # 获取用户列表
GET    /api/users/:id       # 获取单个用户
POST   /api/users           # 创建用户
PUT    /api/users/:id       # 更新用户（完整替换）
PATCH  /api/users/:id       # 更新用户（部分更新）
DELETE /api/users/:id       # 删除用户
```

**响应格式**:
```typescript
// 成功响应
{
  "success": true,
  "data": { /* 实际数据 */ },
  "meta": {
    "timestamp": "2024-01-01T00:00:00Z",
    "requestId": "req_123"
  }
}

// 错误响应
{
  "success": false,
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Validation failed",
    "details": [
      {
        "field": "email",
        "message": "Email is required"
      }
    ]
  },
  "meta": {
    "timestamp": "2024-01-01T00:00:00Z",
    "requestId": "req_123"
  }
}
```

## 安全要求

### 认证和授权

- ✅ 所有 API 端点必须有认证（除了公开端点）
- ✅ 使用 JWT 令牌，有效期 7 天
- ✅ 刷新令牌有效期 30 天
- ✅ 实施基于角色的访问控制 (RBAC)

### 输入验证

- ✅ 所有用户输入必须验证（使用 Zod schemas）
- ✅ API 请求大小限制 10MB
- ✅ 速率限制：100 请求/15 分钟/IP

### 数据安全

- ✅ 密码使用 bcrypt 哈希（成本因子 12）
- ✅ 敏感数据加密存储
- ✅ HTTPS only in production
- ✅ 实施 CORS 策略
- ✅ 设置安全 HTTP headers (helmet.js)

### SQL 注入防护

```typescript
// ✅ 正确：使用参数化查询
const user = await db.query(
  'SELECT * FROM users WHERE email = $1',
  [email]
);

// ❌ 错误：字符串拼接
const user = await db.query(
  `SELECT * FROM users WHERE email = '${email}'`
);
```

## 测试要求

### 单元测试

- ✅ 测试覆盖率目标: 80%
- ✅ 所有业务逻辑函数必须有测试
- ✅ 所有 API 端点必须有测试
- ✅ React 组件使用 React Testing Library

### E2E 测试

- ✅ 关键用户流程必须有 E2E 测试
- ✅ 使用 Playwright
- ✅ 在 CI 中运行

### 测试命名

```typescript
describe('UserService', () => {
  describe('createUser', () => {
    it('should create a user with valid data', async () => {
      // ...
    });

    it('should throw an error when email is duplicate', async () => {
      // ...
    });

    it('should hash the password before saving', async () => {
      // ...
    });
  });
});
```

## Git 工作流程

### 分支策略

- `main` - 生产环境，受保护
- `develop` - 开发环境
- `feature/*` - 新功能
- `fix/*` - Bug 修复
- `hotfix/*` - 紧急修复

### 提交消息格式

使用 Conventional Commits:

```
<type>(<scope>): <subject>

<body>

<footer>
```

**Types**:
- `feat`: 新功能
- `fix`: Bug 修复
- `docs`: 文档更新
- `style`: 代码格式
- `refactor`: 重构
- `perf`: 性能优化
- `test`: 测试
- `chore`: 构建/工具

**示例**:
```
feat(auth): add JWT refresh token support

Implemented automatic token refresh mechanism.
Tokens now refresh 5 minutes before expiration.

Closes #123
```

### Pull Request 流程

1. 创建 feature 分支
2. 开发并提交代码
3. 确保所有测试通过
4. 创建 PR 到 develop
5. 等待代码审查
6. 合并后删除分支

**PR 检查清单**:
- [ ] 所有测试通过
- [ ] Lint 检查通过
- [ ] 类型检查通过
- [ ] 代码已审查
- [ ] 文档已更新
- [ ] Changelog 已更新

## 部署流程

### 环境

- **Development**: 自动部署 `develop` 分支
- **Staging**: 手动触发，测试 `main` 分支
- **Production**: 手动触发，发布 `main` 分支

### 部署步骤

1. 运行所有测试
2. 构建生产版本
3. 运行数据库迁移
4. 部署到服务器
5. 健康检查
6. 监控错误和性能

## 常见陷阱

### ❌ 错误 1: 直接修改 state

```typescript
// ❌ 错误
state.items.push(newItem);

// ✅ 正确
setState(prev => ({ ...prev, items: [...prev.items, newItem] }));
```

### ❌ 错误 2: 忘记 useEffect 依赖

```typescript
// ❌ 错误
useEffect(() => {
  fetchData(userId);
}, []); // 缺少 userId

// ✅ 正确
useEffect(() => {
  fetchData(userId);
}, [userId]);
```

### ❌ 错误 3: 不处理异步错误

```typescript
// ❌ 错误
const data = await api.fetchUser(id);

// ✅ 正确
try {
  const data = await api.fetchUser(id);
} catch (error) {
  logger.error('Failed to fetch user', error);
  throw new ApiError('User fetch failed', { cause: error });
}
```

### ❌ 错误 4: N+1 查询问题

```typescript
// ❌ 错误：N+1 查询
const users = await User.find();
for (const user of users) {
  user.posts = await Post.findByUserId(user.id);
}

// ✅ 正确：使用 JOIN 或预加载
const users = await User.find({
  relations: ['posts']
});
```

## 性能优化

### 前端

- ✅ 使用 React.memo 包裹纯组件
- ✅ 使用 useCallback 缓存回调
- ✅ 使用 useMemo 缓存计算
- ✅ 代码分割（React.lazy + Suspense）
- ✅ 图片懒加载
- ✅ 虚拟滚动（大列表）

### 后端

- ✅ 数据库查询优化（索引、JOIN）
- ✅ 实施缓存策略（Redis）
- ✅ 使用连接池
- ✅ API 响应分页
- ✅ 压缩响应（gzip）

## 监控和日志

### 日志级别

- `error`: 错误和异常
- `warn`: 警告信息
- `info`: 重要事件
- `debug`: 调试信息（仅开发环境）

### 监控指标

- API 响应时间
- 错误率
- 数据库查询性能
- 内存使用
- CPU 使用

---

**重要提示**:
1. 本文档应保持最新，随项目演进更新
2. 所有团队成员都应熟悉本文档
3. 新成员入职时应首先阅读此文档
4. 如有疑问，请在团队会议中讨论

**最后更新**: 2024-01-01
**维护者**: [你的名字]
