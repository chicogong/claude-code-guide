# Skills 使用指南

## 📋 目录

- [什么是 Skills](#什么是-skills)
- [Skills 工作原理](#skills-工作原理)
- [创建你的第一个 Skill](#创建你的第一个-skill)
- [Skill 文件结构](#skill-文件结构)
- [实战示例](#实战示例)
- [最佳实践](#最佳实践)

---

## 什么是 Skills

### 概念

**Skills** 是教会 Claude Code 如何处理特定任务的 Markdown 指南。它们像是给 Claude 的"知识库"或"操作手册"。

### 核心特点

| 特点 | 说明 |
|------|------|
| 📝 Markdown 格式 | 使用简单的 Markdown 编写 |
| 🎯 自动触发 | Claude 根据任务自动决定何时使用 |
| 📚 领域知识 | 教授特定领域的模式和最佳实践 |
| 🔄 可复用 | 一次编写，多次使用 |
| 🚀 即时生效 | 无需重启，创建后立即可用 |

### Skills vs 普通文档的区别

| 普通文档 | Skills |
|---------|--------|
| 需要手动查找和阅读 | 自动在需要时加载 |
| 适合人类阅读 | 为 AI 优化的格式 |
| 静态参考资料 | 动态工作指南 |
| 通用信息 | 针对性强的实操指导 |

### 何时使用 Skills

✅ **适合使用 Skills 的场景：**

- 项目特定的编码模式和规范
- 领域特定的最佳实践（前端设计、API 开发等）
- 框架使用指南（React、Vue、Next.js 等）
- 公司/团队的代码风格指南
- 常见错误和解决方案
- 复杂工作流程的步骤指导

❌ **不适合使用 Skills 的场景：**

- 一次性的任务说明
- 会频繁变动的信息
- 非常基础的通用知识
- 个人偏好（这些应该放在 CLAUDE.md）

---

## Skills 工作原理

### 触发机制

```
用户请求 → Claude 分析任务 → 匹配相关 Skills → 加载 Skill 内容 → 按指南执行
```

**示例流程：**

1. 用户说："帮我创建一个用户登录组件"
2. Claude 分析：这是前端组件开发任务
3. 匹配到 `frontend-design` skill
4. 加载 skill 中的设计指南和最佳实践
5. 按照 skill 指导创建组件

### 自动 vs 手动调用

**自动调用（推荐）：**
```
# Claude 会自动决定何时使用
用户: "创建一个登录表单"
→ 自动加载 frontend-design skill
```

**手动调用（可选）：**
```
# 使用 Skill 工具显式调用
/skill frontend-design
```

### Skills 优先级

当多个 skills 相关时，Claude 会：
1. 加载最相关的 skill
2. 结合多个 skills 的指导
3. 优先使用更具体的 skill

---

## 创建你的第一个 Skill

### 步骤 1: 创建目录结构

```bash
# 在项目根目录
mkdir -p .claude/skills/my-first-skill
```

### 步骤 2: 创建 SKILL.md 文件

```bash
touch .claude/skills/my-first-skill/SKILL.md
```

### 步骤 3: 编写 Skill 内容

最简单的 Skill 模板：

```markdown
---
name: my-first-skill
description: 简短描述这个 skill 的用途
version: 0.1.0
---

# Skill 主要内容

这里是 Claude 会参考的指导内容。

## 第一部分：概述

说明这个 skill 的目的和使用场景。

## 第二部分：具体指导

提供详细的操作步骤和最佳实践。

## 第三部分：示例

展示正确和错误的做法。
```

### 步骤 4: 测试 Skill

向 Claude 提出一个相关任务，观察是否自动使用了这个 skill。

---

## Skill 文件结构

### YAML Frontmatter（必需）

```yaml
---
name: skill-identifier            # 必需：唯一标识符，小写字母和连字符
description: 简短描述             # 必需：一句话说明 skill 用途
version: 0.1.0                    # 可选：版本号
license: MIT                      # 可选：许可证
author: Your Name                 # 可选：作者
tags: [frontend, react, design]   # 可选：标签
---
```

### Markdown 正文（必需）

Skill 的实际内容，使用标准 Markdown 格式。

**推荐结构：**

```markdown
# Skill 名称

简要介绍这个 skill 的目的。

## 使用场景

说明何时应该使用这个 skill。

## 核心原则

列出关键的指导原则。

## 操作步骤

详细的步骤说明。

## 示例

### ✅ 正确示例

\`\`\`typescript
// 好的代码示例
\`\`\`

### ❌ 错误示例

\`\`\`typescript
// 不好的代码示例
\`\`\`

## 常见错误

列出常见的错误和如何避免。

## 检查清单

- [ ] 检查项 1
- [ ] 检查项 2
- [ ] 检查项 3
```

---

## 实战示例

### 示例 1: React 组件开发 Skill

**文件：** `.claude/skills/react-components/SKILL.md`

```markdown
---
name: react-components
description: React 组件开发最佳实践和规范
version: 1.0.0
tags: [react, frontend, components]
---

# React 组件开发指南

本 skill 指导如何创建高质量、可维护的 React 组件。

## 使用场景

当用户要求创建或修改 React 组件时使用此 skill。

## 组件结构规范

### 文件组织

\`\`\`
ComponentName/
├── index.tsx           # 组件主文件
├── ComponentName.tsx   # 组件实现（可选，复杂组件）
├── styles.module.css   # 样式文件
├── types.ts            # 类型定义
└── __tests__/          # 测试文件
    └── ComponentName.test.tsx
\`\`\`

### 组件模板

\`\`\`typescript
import React from 'react';
import styles from './styles.module.css';
import type { ComponentNameProps } from './types';

/**
 * 组件说明
 * @param props - 组件属性
 */
export const ComponentName: React.FC<ComponentNameProps> = ({
  prop1,
  prop2,
  ...otherProps
}) => {
  // 1. Hooks（按顺序：useState, useEffect, 自定义 hooks）
  const [state, setState] = React.useState<string>('');

  // 2. 事件处理函数
  const handleClick = (event: React.MouseEvent) => {
    // 处理逻辑
  };

  // 3. 渲染辅助函数
  const renderContent = () => {
    // 渲染逻辑
  };

  // 4. 主渲染
  return (
    <div className={styles.container} {...otherProps}>
      {renderContent()}
    </div>
  );
};

// 5. 默认属性（如需要）
ComponentName.defaultProps = {
  prop2: 'default value'
};
\`\`\`

## 命名规范

| 类型 | 规范 | 示例 |
|------|------|------|
| 组件名 | PascalCase | `UserProfile`, `LoginForm` |
| Props 接口 | `{组件名}Props` | `UserProfileProps` |
| 事件处理 | `handle{事件}` | `handleClick`, `handleSubmit` |
| 布尔属性 | `is/has/should` | `isLoading`, `hasError` |
| 渲染函数 | `render{内容}` | `renderHeader`, `renderList` |

## TypeScript 类型定义

### Props 类型

\`\`\`typescript
// types.ts
export interface ComponentNameProps {
  // 必需属性
  userId: string;

  // 可选属性
  className?: string;

  // 事件回调
  onSubmit?: (data: FormData) => void;

  // 子元素
  children?: React.ReactNode;

  // HTML 原生属性
  'aria-label'?: string;
}
\`\`\`

### State 类型

\`\`\`typescript
interface FormState {
  email: string;
  password: string;
  errors: Record<string, string>;
}

const [formState, setFormState] = useState<FormState>({
  email: '',
  password: '',
  errors: {}
});
\`\`\`

## 性能优化

### 1. 使用 React.memo

\`\`\`typescript
export const ExpensiveComponent = React.memo<ExpensiveComponentProps>(
  ({ data }) => {
    // 组件实现
  },
  (prevProps, nextProps) => {
    // 自定义比较函数（可选）
    return prevProps.data === nextProps.data;
  }
);
\`\`\`

### 2. 使用 useCallback 和 useMemo

\`\`\`typescript
// ✅ 正确：缓存回调函数
const handleSubmit = useCallback((values: FormData) => {
  onSubmit(values);
}, [onSubmit]);

// ✅ 正确：缓存计算结果
const sortedData = useMemo(
  () => data.sort((a, b) => a.name.localeCompare(b.name)),
  [data]
);
\`\`\`

### 3. 避免内联对象和函数

\`\`\`typescript
// ❌ 错误：每次渲染创建新对象
<Component style={{ margin: 10 }} onClick={() => handleClick()} />

// ✅ 正确：复用对象和函数
const style = { margin: 10 };
const handleClickWrapper = () => handleClick();
<Component style={style} onClick={handleClickWrapper} />
\`\`\`

## 可访问性（a11y）

### 必须遵守的规则

1. **语义化 HTML**
   \`\`\`tsx
   // ✅ 正确
   <button onClick={handleClick}>提交</button>

   // ❌ 错误
   <div onClick={handleClick}>提交</div>
   \`\`\`

2. **ARIA 属性**
   \`\`\`tsx
   <button
     aria-label="关闭对话框"
     aria-pressed={isActive}
     onClick={handleClose}
   >
     ✕
   </button>
   \`\`\`

3. **键盘导航**
   \`\`\`tsx
   const handleKeyDown = (e: React.KeyboardEvent) => {
     if (e.key === 'Enter' || e.key === ' ') {
       handleClick();
     }
   };
   \`\`\`

## 错误处理

### Error Boundary

\`\`\`typescript
class ErrorBoundary extends React.Component<
  { children: React.ReactNode },
  { hasError: boolean }
> {
  state = { hasError: false };

  static getDerivedStateFromError() {
    return { hasError: true };
  }

  componentDidCatch(error: Error, errorInfo: React.ErrorInfo) {
    console.error('Component error:', error, errorInfo);
  }

  render() {
    if (this.state.hasError) {
      return <ErrorFallback />;
    }
    return this.props.children;
  }
}
\`\`\`

## 测试要求

### 单元测试模板

\`\`\`typescript
import { render, screen, fireEvent } from '@testing-library/react';
import { ComponentName } from '../ComponentName';

describe('ComponentName', () => {
  it('should render correctly', () => {
    render(<ComponentName prop1="value" />);
    expect(screen.getByText('expected text')).toBeInTheDocument();
  });

  it('should handle user interaction', () => {
    const mockHandler = jest.fn();
    render(<ComponentName onSubmit={mockHandler} />);

    fireEvent.click(screen.getByRole('button'));
    expect(mockHandler).toHaveBeenCalledTimes(1);
  });
});
\`\`\`

## 检查清单

创建组件前确认：

- [ ] 组件职责单一，不承担过多功能
- [ ] Props 接口清晰，类型完整
- [ ] 所有交互元素可键盘访问
- [ ] 包含必要的 ARIA 属性
- [ ] 性能优化（memo, useCallback, useMemo）
- [ ] 错误边界处理
- [ ] 单元测试覆盖
- [ ] 组件文档完整

## 常见错误

### ❌ 错误 1: 在渲染中修改 state

\`\`\`typescript
// ❌ 错误
const Component = () => {
  const [count, setCount] = useState(0);
  setCount(count + 1); // 错误！导致无限循环
  return <div>{count}</div>;
};

// ✅ 正确
const Component = () => {
  const [count, setCount] = useState(0);
  useEffect(() => {
    setCount(count + 1);
  }, []); // 在 effect 中修改
  return <div>{count}</div>;
};
\`\`\`

### ❌ 错误 2: 忘记依赖项

\`\`\`typescript
// ❌ 错误
useEffect(() => {
  fetchData(userId);
}, []); // 缺少 userId 依赖

// ✅ 正确
useEffect(() => {
  fetchData(userId);
}, [userId]);
\`\`\`

### ❌ 错误 3: 过度使用 useEffect

\`\`\`typescript
// ❌ 错误：不需要 effect
const [firstName, setFirstName] = useState('');
const [lastName, setLastName] = useState('');
const [fullName, setFullName] = useState('');

useEffect(() => {
  setFullName(\`\${firstName} \${lastName}\`);
}, [firstName, lastName]);

// ✅ 正确：直接计算
const fullName = \`\${firstName} \${lastName}\`;
\`\`\`

---

遵循此 skill 可确保创建高质量、可维护的 React 组件。
\`\`\`

### 示例 2: API 开发 Skill

**文件：** `.claude/skills/api-development/SKILL.md`

```markdown
---
name: api-development
description: RESTful API 开发最佳实践
version: 1.0.0
tags: [api, backend, rest]
---

# API 开发指南

创建安全、高效、易维护的 RESTful API。

## 使用场景

开发或修改 API 端点时使用此 skill。

## API 设计原则

### 1. RESTful 资源命名

| 操作 | HTTP 方法 | 路径 | 说明 |
|------|----------|------|------|
| 列表 | GET | `/users` | 获取所有用户 |
| 详情 | GET | `/users/:id` | 获取单个用户 |
| 创建 | POST | `/users` | 创建新用户 |
| 更新 | PUT/PATCH | `/users/:id` | 更新用户 |
| 删除 | DELETE | `/users/:id` | 删除用户 |

**命名规范：**
- ✅ 使用复数名词：`/users`, `/products`
- ✅ 使用小写字母和连字符：`/user-profiles`
- ❌ 避免动词：`/getUsers`, `/createUser`
- ❌ 避免嵌套过深：最多 3 层

### 2. 状态码使用

\`\`\`typescript
// 成功响应
200 OK           // GET, PUT, PATCH 成功
201 Created      // POST 创建成功
204 No Content   // DELETE 成功

// 客户端错误
400 Bad Request          // 请求参数错误
401 Unauthorized         // 未认证
403 Forbidden            // 已认证但无权限
404 Not Found            // 资源不存在
422 Unprocessable Entity // 验证失败

// 服务器错误
500 Internal Server Error // 服务器错误
503 Service Unavailable   // 服务不可用
\`\`\`

### 3. 响应格式

**成功响应：**
\`\`\`json
{
  "success": true,
  "data": {
    "id": "123",
    "name": "John Doe",
    "email": "john@example.com"
  },
  "meta": {
    "timestamp": "2024-01-01T00:00:00Z"
  }
}
\`\`\`

**错误响应：**
\`\`\`json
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
    "requestId": "req_123456"
  }
}
\`\`\`

## 端点实现模板（Express + TypeScript）

\`\`\`typescript
import { Router, Request, Response, NextFunction } from 'express';
import { z } from 'zod';
import { validateRequest } from '../middleware/validation';
import { authenticate } from '../middleware/auth';
import { UserService } from '../services/UserService';

const router = Router();
const userService = new UserService();

// 请求验证 schema
const createUserSchema = z.object({
  body: z.object({
    name: z.string().min(1).max(100),
    email: z.string().email(),
    password: z.string().min(8)
  })
});

/**
 * @route POST /api/users
 * @desc Create a new user
 * @access Public
 */
router.post(
  '/users',
  validateRequest(createUserSchema),
  async (req: Request, res: Response, next: NextFunction) => {
    try {
      const userData = req.body;

      // 业务逻辑
      const user = await userService.create(userData);

      // 成功响应
      res.status(201).json({
        success: true,
        data: user,
        meta: {
          timestamp: new Date().toISOString()
        }
      });
    } catch (error) {
      next(error); // 传递给错误处理中间件
    }
  }
);

/**
 * @route GET /api/users/:id
 * @desc Get user by ID
 * @access Private
 */
router.get(
  '/users/:id',
  authenticate,
  async (req: Request, res: Response, next: NextFunction) => {
    try {
      const { id } = req.params;

      const user = await userService.findById(id);

      if (!user) {
        return res.status(404).json({
          success: false,
          error: {
            code: 'USER_NOT_FOUND',
            message: 'User not found'
          }
        });
      }

      res.status(200).json({
        success: true,
        data: user
      });
    } catch (error) {
      next(error);
    }
  }
);

export default router;
\`\`\`

## 安全最佳实践

### 1. 输入验证

\`\`\`typescript
// ✅ 正确：使用验证库
import { z } from 'zod';

const schema = z.object({
  email: z.string().email(),
  age: z.number().min(0).max(120)
});

const result = schema.safeParse(input);
if (!result.success) {
  throw new ValidationError(result.error);
}
\`\`\`

### 2. SQL 注入防护

\`\`\`typescript
// ❌ 错误：字符串拼接
const query = \`SELECT * FROM users WHERE email = '\${email}'\`;

// ✅ 正确：参数化查询
const query = 'SELECT * FROM users WHERE email = ?';
const result = await db.query(query, [email]);
\`\`\`

### 3. 认证和授权

\`\`\`typescript
// JWT 认证中间件
export const authenticate = async (
  req: Request,
  res: Response,
  next: NextFunction
) => {
  try {
    const token = req.headers.authorization?.replace('Bearer ', '');

    if (!token) {
      return res.status(401).json({
        success: false,
        error: {
          code: 'UNAUTHORIZED',
          message: 'Authentication required'
        }
      });
    }

    const decoded = jwt.verify(token, process.env.JWT_SECRET!);
    req.user = decoded;
    next();
  } catch (error) {
    res.status(401).json({
      success: false,
      error: {
        code: 'INVALID_TOKEN',
        message: 'Invalid or expired token'
      }
    });
  }
};
\`\`\`

### 4. 速率限制

\`\`\`typescript
import rateLimit from 'express-rate-limit';

const limiter = rateLimit({
  windowMs: 15 * 60 * 1000, // 15 分钟
  max: 100, // 最多 100 个请求
  message: {
    success: false,
    error: {
      code: 'RATE_LIMIT_EXCEEDED',
      message: 'Too many requests, please try again later'
    }
  }
});

app.use('/api/', limiter);
\`\`\`

## 分页和过滤

\`\`\`typescript
interface PaginationParams {
  page?: number;
  limit?: number;
  sortBy?: string;
  order?: 'asc' | 'desc';
}

router.get('/users', async (req: Request, res: Response) => {
  const {
    page = 1,
    limit = 10,
    sortBy = 'createdAt',
    order = 'desc'
  } = req.query as PaginationParams;

  const skip = (page - 1) * limit;

  const [users, total] = await Promise.all([
    userService.findMany({
      skip,
      take: limit,
      orderBy: { [sortBy]: order }
    }),
    userService.count()
  ]);

  res.json({
    success: true,
    data: users,
    meta: {
      pagination: {
        page,
        limit,
        total,
        totalPages: Math.ceil(total / limit)
      }
    }
  });
});
\`\`\`

## 错误处理

### 全局错误处理中间件

\`\`\`typescript
import { Request, Response, NextFunction } from 'express';

class AppError extends Error {
  constructor(
    public statusCode: number,
    public code: string,
    message: string
  ) {
    super(message);
  }
}

export const errorHandler = (
  error: Error,
  req: Request,
  res: Response,
  next: NextFunction
) => {
  if (error instanceof AppError) {
    return res.status(error.statusCode).json({
      success: false,
      error: {
        code: error.code,
        message: error.message
      },
      meta: {
        timestamp: new Date().toISOString(),
        path: req.path
      }
    });
  }

  // 未预期的错误
  console.error('Unexpected error:', error);
  res.status(500).json({
    success: false,
    error: {
      code: 'INTERNAL_SERVER_ERROR',
      message: 'An unexpected error occurred'
    }
  });
};
\`\`\`

## 测试

\`\`\`typescript
import request from 'supertest';
import app from '../app';

describe('POST /api/users', () => {
  it('should create a new user', async () => {
    const userData = {
      name: 'John Doe',
      email: 'john@example.com',
      password: 'password123'
    };

    const response = await request(app)
      .post('/api/users')
      .send(userData)
      .expect(201);

    expect(response.body.success).toBe(true);
    expect(response.body.data.email).toBe(userData.email);
  });

  it('should return 400 for invalid data', async () => {
    const response = await request(app)
      .post('/api/users')
      .send({ name: 'John' }) // 缺少必需字段
      .expect(400);

    expect(response.body.success).toBe(false);
  });
});
\`\`\`

## 检查清单

- [ ] 遵循 RESTful 命名规范
- [ ] 使用正确的 HTTP 状态码
- [ ] 实现输入验证
- [ ] 添加认证和授权
- [ ] 实现速率限制
- [ ] 统一的错误响应格式
- [ ] 添加请求日志
- [ ] 编写 API 测试
- [ ] 添加 API 文档（Swagger/OpenAPI）

---

遵循此 skill 可确保 API 安全、高效且易于维护。
\`\`\`

### 示例 3: Git 提交规范 Skill

**文件：** `.claude/skills/git-commit-standards/SKILL.md`

```markdown
---
name: git-commit-standards
description: Git 提交信息规范（Conventional Commits）
version: 1.0.0
tags: [git, version-control]
---

# Git 提交规范

遵循 Conventional Commits 标准编写清晰、一致的提交信息。

## 提交消息格式

\`\`\`
<type>(<scope>): <subject>

<body>

<footer>
\`\`\`

### Type（类型）

| 类型 | 说明 | 示例 |
|------|------|------|
| feat | 新功能 | feat: 添加用户登录功能 |
| fix | Bug 修复 | fix: 修复登录页面跳转错误 |
| docs | 文档更新 | docs: 更新 README 安装说明 |
| style | 代码格式（不影响功能） | style: 格式化代码缩进 |
| refactor | 重构（不是新功能或 bug 修复） | refactor: 重构用户模块 |
| perf | 性能优化 | perf: 优化数据库查询 |
| test | 测试相关 | test: 添加登录功能测试 |
| chore | 构建/工具/依赖 | chore: 升级 React 到 18.0 |
| ci | CI/CD 相关 | ci: 添加 GitHub Actions |
| revert | 回滚提交 | revert: 回滚 commit abc123 |

### Scope（范围）- 可选

\`\`\`
feat(auth): 添加 JWT 认证
fix(payment): 修复支付回调错误
docs(api): 更新 API 文档
\`\`\`

### Subject（主题）

- 使用祈使句，现在时
- 不要首字母大写
- 结尾不加句号
- 限制在 50 字符内

### Body（正文）- 可选

详细说明修改的原因和方式。

### Footer（页脚）- 可选

- Breaking changes（破坏性变更）
- Issue 引用

## 示例

### 简单提交

\`\`\`
feat: 添加用户注册功能
\`\`\`

### 完整提交

\`\`\`
feat(auth): 添加 JWT 认证支持

实现基于 JWT 的身份认证系统，替换原有的 session 机制。
提供更好的可扩展性和性能。

BREAKING CHANGE: 移除 session 中间件
Closes #123
\`\`\`

## 检查清单

- [ ] 使用正确的 type
- [ ] subject 简洁明了
- [ ] 使用祈使句
- [ ] 如有破坏性变更，注明 BREAKING CHANGE

---

每次提交前检查这个 skill，确保提交信息清晰一致。
\`\`\`

---

## 最佳实践

### 1. Skill 命名

- ✅ 使用小写字母和连字符：`frontend-design`, `api-development`
- ✅ 描述性强：能从名字看出用途
- ❌ 避免过于宽泛：`best-practices`（太模糊）
- ❌ 避免过于具体：`button-component-rules`（太狭窄）

### 2. 内容组织

**清晰的层次结构：**
```markdown
# 一级标题：Skill 名称
## 二级标题：主要部分
### 三级标题：子部分
```

**使用列表和表格：**
```markdown
| 类型 | 说明 | 示例 |
|------|------|------|
| ... | ... | ... |
```

**代码示例对比：**
```markdown
### ✅ 正确做法
\`\`\`typescript
// 好的代码
\`\`\`

### ❌ 错误做法
\`\`\`typescript
// 不好的代码
\`\`\`
```

### 3. 保持简洁

- 每个 skill 专注一个主题
- 避免过长（建议 500-2000 行）
- 提供检查清单
- 包含实际可运行的代码示例

### 4. 定期更新

- 随项目演进更新
- 添加新发现的最佳实践
- 移除过时的内容
- 记录版本变更

### 5. 团队协作

- 让团队成员审核 skill
- 在 PR 中讨论 skill 内容
- 统一团队的理解
- 版本控制 skill 文件

---

## Skills 调试

### 如何知道 Skill 是否被使用？

Claude 在使用 skill 时通常会提及，例如：
```
根据 react-components skill 的指导，我会创建...
```

### Skill 没有生效？

1. **检查文件位置**：确保在 `.claude/skills/{skill-name}/SKILL.md`
2. **检查 YAML frontmatter**：确保格式正确，有 `name` 和 `description`
3. **重启会话**：有时需要新建对话
4. **描述更具体**：让 description 更准确地描述使用场景

### 手动加载 Skill

```
请参考 react-components skill 来创建这个组件
```

---

## 下一步

- 📖 阅读 [Templates 指南](03-Templates指南.md)
- 🎯 查看 [Skill 示例文件](../examples/skills/)
- 🚀 创建你的第一个 Skill

---

**提示**: Skill 是 Claude Code 最强大的功能之一。投入时间编写高质量的 skills，会大幅提升开发效率！
