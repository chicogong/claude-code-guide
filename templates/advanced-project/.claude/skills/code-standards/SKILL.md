---
name: code-standards
description: 项目代码规范和最佳实践，包括 TypeScript、React、API 设计等
version: 1.0.0
tags: [standards, typescript, react, best-practices]
---

# 代码规范 Skill

本 Skill 定义了项目的代码规范和最佳实践。

## TypeScript 规范

### 类型定义

```typescript
// ✅ 正确：使用 interface 定义对象
interface User {
  id: string;
  name: string;
  email: string;
}

// ✅ 正确：使用 type 定义联合类型
type Status = 'pending' | 'approved' | 'rejected';

// ❌ 错误：使用 any
const data: any = fetchData(); // 禁止

// ✅ 正确：使用具体类型或 unknown
const data: User = fetchData();
```

### 函数类型注解

```typescript
// ✅ 所有函数必须有返回类型
function getUser(id: string): Promise<User> {
  return api.fetchUser(id);
}

// ✅ 箭头函数也需要
const calculateTotal = (items: Item[]): number => {
  return items.reduce((sum, item) => sum + item.price, 0);
};
```

## React 组件规范

### Props 类型定义

```typescript
// ✅ 正确：单独定义 Props 接口
interface UserCardProps {
  user: User;
  onEdit?: (user: User) => void;
  className?: string;
}

export const UserCard: React.FC<UserCardProps> = ({
  user,
  onEdit,
  className
}) => {
  // ...
};
```

### Hooks 使用顺序

```typescript
export const Component = () => {
  // 1. useState
  const [state, setState] = useState('');

  // 2. useReducer
  const [data, dispatch] = useReducer(reducer, initialState);

  // 3. useRef
  const ref = useRef<HTMLDivElement>(null);

  // 4. useContext
  const theme = useContext(ThemeContext);

  // 5. 自定义 hooks
  const user = useAuth();

  // 6. useEffect
  useEffect(() => {
    // ...
  }, []);

  // 7. 事件处理
  const handleClick = () => {
    // ...
  };

  // 8. 渲染
  return <div>...</div>;
};
```

### 性能优化

```typescript
// ✅ 使用 React.memo 包裹纯组件
export const ExpensiveComponent = React.memo<Props>(({ data }) => {
  return <div>{data}</div>;
});

// ✅ 使用 useCallback 缓存回调
const handleSubmit = useCallback((values: FormData) => {
  onSubmit(values);
}, [onSubmit]);

// ✅ 使用 useMemo 缓存计算结果
const sortedData = useMemo(
  () => data.sort((a, b) => a.name.localeCompare(b.name)),
  [data]
);
```

## API 设计规范

### 端点命名

```
GET    /api/resources           # 列表
GET    /api/resources/:id       # 详情
POST   /api/resources           # 创建
PUT    /api/resources/:id       # 更新（完整）
PATCH  /api/resources/:id       # 更新（部分）
DELETE /api/resources/:id       # 删除
```

### 控制器结构

```typescript
export class UserController {
  constructor(private userService: UserService) {}

  async getUsers(req: Request, res: Response): Promise<void> {
    try {
      const users = await this.userService.findAll();

      res.json({
        success: true,
        data: users,
        meta: { timestamp: new Date().toISOString() }
      });
    } catch (error) {
      next(error);
    }
  }
}
```

## 错误处理

### 自定义错误类

```typescript
export class AppError extends Error {
  constructor(
    public statusCode: number,
    public code: string,
    message: string
  ) {
    super(message);
    this.name = 'AppError';
  }
}

// 使用
if (!user) {
  throw new AppError(404, 'USER_NOT_FOUND', 'User not found');
}
```

### Try-Catch 规范

```typescript
// ✅ 所有异步操作都要处理错误
try {
  const data = await api.fetchData();
  return processData(data);
} catch (error) {
  logger.error('Data fetch failed', error);
  throw new AppError(500, 'FETCH_ERROR', 'Failed to fetch data');
}
```

## 命名规范

| 类型 | 规范 | 示例 |
|------|------|------|
| 变量/函数 | camelCase | `getUserData`, `isLoading` |
| 类/接口 | PascalCase | `UserService`, `ApiResponse` |
| 常量 | UPPER_SNAKE_CASE | `API_BASE_URL` |
| 组件 | PascalCase | `UserProfile` |
| 文件 | kebab-case | `user-service.ts` |

## 检查清单

创建代码前确认：

- [ ] 所有类型都已定义（无 any）
- [ ] 函数有返回类型注解
- [ ] Props 接口完整
- [ ] 错误处理完善
- [ ] 命名符合规范
- [ ] 代码已格式化（Prettier）
- [ ] Lint 检查通过
