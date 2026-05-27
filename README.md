# 基于微信小程序的在线学习平台

## 项目结构

```
├── backend/            # Spring Boot 后端
├── miniprogram/        # 微信小程序客户端
├── admin/              # React + Ant Design 后台管理系统
└── 技术设计文档.docx    # 项目技术设计文档
```

## 技术栈

| 端 | 技术 |
|---|---|
| 后端 | Spring Boot 2.7 + JPA + MySQL 8.0 + Redis |
| 小程序 | 微信小程序原生框架 (WXML/WXSS/JS) |
| 后台管理 | React 18 + Ant Design 5 + Axios |
| 直播 | WebSocket + 欢拓云直播（RTMP推流/HLS拉流）|

## 快速启动

### 1. 后端

```bash
# 确保已安装 JDK 11+、Maven、MySQL 8.0
# 创建数据库
mysql -u root -p -e "CREATE DATABASE learning_platform CHARACTER SET utf8mb4;"

# 修改 application.yml 中的数据库配置
cd backend
mvn spring-boot:run
# 启动后自动初始化示例数据，API 运行在 http://localhost:8080
```

### 2. 后台管理系统

```bash
cd admin
npm install
npm start
# 运行在 http://localhost:3000
```

### 3. 微信小程序

- 使用微信开发者工具打开 `miniprogram/` 目录
- 修改 `app.js` 中的 `baseUrl` 为后端地址

## 示例账号

| 角色 | 用户名 | 密码 |
|---|---|---|
| 管理员 | admin | admin123 |
| 教师 | teacher1 / teacher2 / teacher3 | 123456 |
| 学生 | student1 / student2 / student3 | 123456 |

## 功能模块

- **课程模块**：课程搜索、分类浏览、详情查看、报名购买（砍价/拼团）、录播/直播观看
- **课表模块**（新增特色功能）：周视图课表、今日课程、周次切换、课前提醒、时间冲突检测
- **论坛模块**：发帖、回复、浏览量统计（Redis缓存）
- **个人中心**：我的课程、订单、帖子、优惠券、设置
- **后台管理**：数据概览、课程管理、用户管理、类目管理、论坛管理、课表管理

## 主色调

- 主色：`#2DB57B`（清新绿）
- 风格：清新、专业、高级感
