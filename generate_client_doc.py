# -*- coding: utf-8 -*-
from docx import Document
from docx.shared import Pt, Inches, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
import os

doc = Document()

style = doc.styles['Normal']
font = style.font
font.name = '微软雅黑'
font.size = Pt(11)
style.element.rPr.rFonts.set(qn('w:eastAsia'), '微软雅黑')

for i in range(1, 4):
    hs = doc.styles[f'Heading {i}']
    hs.font.name = '微软雅黑'
    hs.font.color.rgb = RGBColor(0x2D, 0xB5, 0x7B)
    hs.element.rPr.rFonts.set(qn('w:eastAsia'), '微软雅黑')


def add_table(headers, rows):
    table = doc.add_table(rows=1 + len(rows), cols=len(headers))
    table.style = 'Light Grid Accent 1'
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, h in enumerate(headers):
        cell = table.rows[0].cells[i]
        cell.text = h
        for p in cell.paragraphs:
            for r in p.runs:
                r.bold = True
    for ri, row in enumerate(rows):
        for ci, val in enumerate(row):
            table.rows[ri + 1].cells[ci].text = str(val)
    doc.add_paragraph()


def tip(text):
    p = doc.add_paragraph()
    r = p.add_run(f'💡 {text}')
    r.font.color.rgb = RGBColor(0xFF, 0x8C, 0x00)
    r.font.size = Pt(10)


def step(num, text):
    p = doc.add_paragraph()
    r = p.add_run(f'步骤 {num}：')
    r.bold = True
    p.add_run(text)


# ========== 封面 ==========
for _ in range(6):
    doc.add_paragraph()
title = doc.add_paragraph()
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = title.add_run('基于微信小程序的在线学习平台')
r.font.size = Pt(28)
r.bold = True
r.font.color.rgb = RGBColor(0x2D, 0xB5, 0x7B)
r.font.name = '微软雅黑'
r.element.rPr.rFonts.set(qn('w:eastAsia'), '微软雅黑')

sub = doc.add_paragraph()
sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = sub.add_run('项目部署与使用指导手册')
r.font.size = Pt(18)
r.font.color.rgb = RGBColor(0x66, 0x66, 0x66)
r.font.name = '微软雅黑'
r.element.rPr.rFonts.set(qn('w:eastAsia'), '微软雅黑')

for _ in range(4):
    doc.add_paragraph()
info = doc.add_paragraph()
info.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = info.add_run('本文档包含：环境搭建 · 项目部署 · 后台管理使用 · 答辩演示指导 · 代码框架说明')
r.font.size = Pt(11)
r.font.color.rgb = RGBColor(0x99, 0x99, 0x99)

doc.add_page_break()

# ========== 目录页 ==========
doc.add_heading('目 录', level=1)
toc_items = [
    '一、项目总体介绍',
    '二、需要安装的软件清单',
    '三、环境安装教程（JDK / Maven / MySQL / Redis / Node.js）',
    '四、后端项目部署启动（IntelliJ IDEA）',
    '五、后台管理系统启动与使用教程',
    '六、微信小程序启动教程',
    '七、答辩演示操作指南（附录屏建议）',
    '八、小程序代码框架说明（每个文件作用介绍）',
    '九、后端代码框架说明',
    '十、数据库设计说明',
    '十一、示例账号汇总',
    '十二、常见问题排查（FAQ）',
]
for item in toc_items:
    doc.add_paragraph(item, style='List Number')

doc.add_page_break()

# ========== 一、项目总体介绍 ==========
doc.add_heading('一、项目总体介绍', level=1)
doc.add_paragraph(
    '本项目是一个基于微信小程序的在线学习平台，采用前后端分离的三端架构：'
)
doc.add_paragraph('• 用户端：微信小程序（学生使用，浏览课程、报名学习、查看课表、论坛交流）')
doc.add_paragraph('• 管理端：React 后台管理系统（管理员使用，管理课程、用户、论坛等）')
doc.add_paragraph('• 服务端：Spring Boot 后端 API（提供数据接口，连接数据库）')
doc.add_paragraph()
doc.add_heading('技术栈', level=2)
add_table(
    ['端', '技术', '说明'],
    [
        ['后端', 'Spring Boot 2.7 + JPA + MySQL 8.0 + Redis', 'Java Web 框架 + 数据库'],
        ['小程序', '微信原生框架 (WXML / WXSS / JS)', '微信小程序开发'],
        ['管理后台', 'React 18 + Ant Design 5 + Axios', '网页版管理系统'],
        ['认证', 'JWT (JSON Web Token)', '用户登录认证方式'],
    ]
)

doc.add_heading('功能模块', level=2)
doc.add_paragraph('• 课程模块：课程搜索、分类浏览、详情查看、报名购买、录播/直播观看')
doc.add_paragraph('• 课表模块：周视图课表、今日课程、周次切换、课前提醒、时间冲突检测')
doc.add_paragraph('• 论坛模块：发帖、回复、浏览量统计（Redis 缓存加速）')
doc.add_paragraph('• 个人中心：我的课程、我的订单、我的帖子、优惠券、个人设置')
doc.add_paragraph('• 后台管理：数据概览看板、课程管理、用户管理、类目管理、论坛管理、课表管理')
doc.add_page_break()

# ========== 二、需要安装的软件清单 ==========
doc.add_heading('二、需要安装的软件清单', level=1)
doc.add_paragraph('在部署项目之前，需要先安装以下 7 个软件。请按照下表的顺序逐一安装：')
add_table(
    ['序号', '软件名称', '版本要求', '用途', '下载地址'],
    [
        ['1', 'JDK', '11 或以上', 'Java 运行环境', 'https://adoptium.net/temurin/releases/?version=11'],
        ['2', 'Maven', '3.6 或以上', 'Java 项目构建工具', 'https://maven.apache.org/download.cgi'],
        ['3', 'MySQL', '8.0', '数据库存储', 'https://dev.mysql.com/downloads/installer/'],
        ['4', 'Redis', '最新版', '缓存加速', 'https://github.com/tporadowski/redis/releases'],
        ['5', 'Node.js', '16 或以上', '后台管理系统运行', 'https://nodejs.org/zh-cn'],
        ['6', 'IntelliJ IDEA', '社区版(免费)', 'Java 开发工具', 'https://www.jetbrains.com/idea/download/'],
        ['7', '微信开发者工具', '最新版', '小程序开发调试', 'https://developers.weixin.qq.com/miniprogram/dev/devtools/download.html'],
    ]
)
tip('所有软件都选择 Windows 64位 版本下载。安装路径尽量避免包含中文或空格。')
doc.add_page_break()

# ========== 三、环境安装教程 ==========
doc.add_heading('三、环境安装教程', level=1)

doc.add_heading('3.1 JDK 11 安装', level=2)
step(1, '打开下载地址 https://adoptium.net/temurin/releases/?version=11，选择 Windows x64 的 .msi 安装包下载')
step(2, '双击下载的 .msi 文件，一路点"下一步"完成安装，记住安装路径')
step(3, '配置环境变量：右键"此电脑" → 属性 → 高级系统设置 → 环境变量')
doc.add_paragraph('    a) 系统变量中新建：变量名 JAVA_HOME，变量值填 JDK 安装路径')
doc.add_paragraph('    b) 编辑 Path 变量，新增一行：%JAVA_HOME%\\bin')
step(4, '验证：打开命令提示符（Win+R 输入 cmd），输入 java -version，看到版本号即成功')

doc.add_heading('3.2 Maven 安装', level=2)
step(1, '下载 https://maven.apache.org/download.cgi 的 Binary zip archive')
step(2, '解压到无中文路径，如 C:\\apache-maven-3.9.6')
step(3, '系统变量新建 MAVEN_HOME = C:\\apache-maven-3.9.6，Path 中添加 %MAVEN_HOME%\\bin')
step(4, '配置阿里云镜像加速（重要！否则下载依赖很慢）：')
doc.add_paragraph('    打开 C:\\apache-maven-3.9.6\\conf\\settings.xml，在 <mirrors> 标签内添加：')
doc.add_paragraph('    <mirror>')
doc.add_paragraph('      <id>aliyun</id>')
doc.add_paragraph('      <mirrorOf>central</mirrorOf>')
doc.add_paragraph('      <url>https://maven.aliyun.com/repository/central</url>')
doc.add_paragraph('    </mirror>')
step(5, '验证：命令提示符输入 mvn -version')

doc.add_heading('3.3 MySQL 8.0 安装', level=2)
step(1, '下载 MySQL Installer（选大的那个 300MB+）')
step(2, '安装类型选 Developer Default')
step(3, '配置时 Root 密码必须设为：root（与项目配置一致）')
tip('密码必须是 root，否则需要修改项目的 application.yml 配置文件')
step(4, '验证：命令提示符输入 mysql -u root -p，输入密码 root，进入 mysql> 即成功')

doc.add_heading('3.4 Redis 安装', level=2)
step(1, '下载 https://github.com/tporadowski/redis/releases 的 .msi 文件')
step(2, '安装时勾选"Add to PATH"，端口保持 6379')
step(3, '安装后 Redis 自动作为 Windows 服务启动')
step(4, '验证：命令提示符输入 redis-cli ping，返回 PONG 即成功')

doc.add_heading('3.5 Node.js 安装', level=2)
step(1, '下载 https://nodejs.org LTS 版本的 Windows 安装包')
step(2, '双击安装，一路下一步即可')
step(3, '配置 npm 镜像：命令提示符输入 npm config set registry https://registry.npmmirror.com')
step(4, '验证：输入 node -v 和 npm -v 都能显示版本号')

doc.add_heading('3.6 IntelliJ IDEA 安装', level=2)
step(1, '下载 Community Edition（社区版，免费）')
step(2, '安装完成后首次启动，配置 Maven：File → Settings → 搜索 Maven')
doc.add_paragraph('    Maven home path 设为 C:\\apache-maven-3.9.6')
doc.add_paragraph('    User settings file 勾选 Override，选择 settings.xml')

doc.add_heading('3.7 微信开发者工具安装', level=2)
step(1, '下载"稳定版 Windows 64"')
step(2, '安装后使用微信扫码登录')
doc.add_page_break()

# ========== 四、后端项目部署启动 ==========
doc.add_heading('四、后端项目部署启动（IntelliJ IDEA）', level=1)
doc.add_paragraph('这是最关键的一步，后端是整个系统的核心，必须先启动后端。')

doc.add_heading('4.1 初始化数据库', level=2)
step(1, '打开命令提示符，输入：mysql -u root -proot')
doc.add_paragraph('    注意：-p 和 root 之间没有空格')
step(2, '在 mysql> 提示符下依次执行以下 SQL 命令：')
doc.add_paragraph('    CREATE DATABASE learning_platform CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci;')
doc.add_paragraph('    USE learning_platform;')
doc.add_paragraph('    SOURCE F:/26dan/基于微信小程序的在线学习平台的设计与实现/learning_platform.sql;')
tip('SOURCE 路径中使用正斜杠 / 而不是反斜杠 \\，根据实际项目位置修改路径')
step(3, '输入 SHOW TABLES; 看到多个表名即导入成功，输入 exit 退出')

doc.add_heading('4.2 用 IDEA 打开后端项目', level=2)
step(1, '打开 IntelliJ IDEA')
step(2, '选择 File → Open，找到项目中的 backend 文件夹并选中，点 OK')
step(3, '弹出对话框选择"Trust Project"')
step(4, '等待右下角进度条完成（Maven 下载依赖，首次约 5-15 分钟）')
tip('如果下载很慢，检查 Maven 阿里云镜像是否配置正确')

doc.add_heading('4.3 检查配置文件', level=2)
doc.add_paragraph('在 IDEA 左侧文件树中找到 src/main/resources/application.yml，确认：')
doc.add_paragraph('• 数据库密码 password: root（改成你实际的 MySQL 密码）')
doc.add_paragraph('• Redis 默认 localhost:6379 无需修改')

doc.add_heading('4.4 启动后端', level=2)
step(1, '在文件树中找到 src/main/java/com/learn/platform/LearningPlatformApplication.java')
step(2, '双击打开该文件')
step(3, '点击 main 方法左侧的绿色三角形 ▶ → 选择 Run')
step(4, '看到底部 Run 窗口显示"Started LearningPlatformApplication"即启动成功')
tip('后端运行在 http://localhost:8080，首次启动会自动创建示例数据（管理员、教师、学生账号）')
doc.add_page_break()

# ========== 五、后台管理系统启动与使用教程 ==========
doc.add_heading('五、后台管理系统启动与使用教程', level=1)
doc.add_paragraph('后台管理系统是一个网页版的管理面板，管理员可以在这里管理课程、用户、论坛等所有数据。')

doc.add_heading('5.1 启动后台管理系统', level=2)
doc.add_paragraph('前提条件：后端必须已经启动（第四步完成）')
step(1, '打开命令提示符（Win+R 输入 cmd）')
step(2, '进入 admin 目录：cd F:\\26dan\\基于微信小程序的在线学习平台的设计与实现\\admin')
step(3, '首次使用需安装依赖：npm install（等待 2-5 分钟）')
step(4, '启动系统：npm start')
step(5, '浏览器会自动打开 http://localhost:3000，如果没有请手动输入该地址')

doc.add_heading('5.2 登录后台', level=2)
doc.add_paragraph('打开浏览器后会看到登录页面：')
doc.add_paragraph('• 用户名：admin')
doc.add_paragraph('• 密码：admin123')
doc.add_paragraph('• 点击"登录"按钮进入管理后台')

doc.add_heading('5.3 后台各功能模块使用说明', level=2)

doc.add_heading('5.3.1 数据概览（Dashboard）', level=3)
doc.add_paragraph('登录后默认进入数据概览页面，展示平台整体运营数据：')
doc.add_paragraph('• 用户总数、课程总数、订单总数等统计卡片')
doc.add_paragraph('• 可以一目了然掌握平台整体情况')

doc.add_heading('5.3.2 课程管理', level=3)
doc.add_paragraph('点击左侧菜单"课程管理"，可以进行以下操作：')
doc.add_paragraph('• 查看课程列表：以表格形式展示所有课程信息')
doc.add_paragraph('• 新增课程：点击"新增"按钮，填写课程名称、描述、价格、分类、教师等信息')
doc.add_paragraph('• 编辑课程：点击某条课程的"编辑"按钮，修改课程信息')
doc.add_paragraph('• 删除课程：点击"删除"按钮，确认后移除课程')
doc.add_paragraph('• 搜索课程：在搜索框中输入关键词快速查找')

doc.add_heading('5.3.3 用户管理', level=3)
doc.add_paragraph('点击左侧菜单"用户管理"（仅管理员可见）：')
doc.add_paragraph('• 查看所有注册用户（学生、教师、管理员）')
doc.add_paragraph('• 可以修改用户角色、启用/禁用用户')
doc.add_paragraph('• 查看用户详情信息')

doc.add_heading('5.3.4 类目管理', level=3)
doc.add_paragraph('点击左侧菜单"类目管理"（仅管理员可见）：')
doc.add_paragraph('• 管理课程分类（如：编程开发、考研辅导、语言学习等）')
doc.add_paragraph('• 可以新增、编辑、删除分类')
doc.add_paragraph('• 设置分类的排序顺序和图标')

doc.add_heading('5.3.5 论坛管理', level=3)
doc.add_paragraph('点击左侧菜单"论坛管理"：')
doc.add_paragraph('• 查看所有论坛帖子')
doc.add_paragraph('• 删除违规帖子')
doc.add_paragraph('• 查看帖子详情和回复内容')

doc.add_heading('5.3.6 课表管理', level=3)
doc.add_paragraph('点击左侧菜单"课表管理"：')
doc.add_paragraph('• 查看所有学生的课表安排')
doc.add_paragraph('• 管理课程时间和教室安排')
doc.add_page_break()

# ========== 六、微信小程序启动教程 ==========
doc.add_heading('六、微信小程序启动教程', level=1)
doc.add_paragraph('前提条件：后端必须已经启动（第四步完成）')

step(1, '打开微信开发者工具，使用微信扫码登录')
step(2, '选择"导入项目"')
step(3, '项目目录选择：F:\\26dan\\基于微信小程序的在线学习平台的设计与实现\\miniprogram')
step(4, 'AppID 选择"测试号"（如果没有正式 AppID）')
step(5, '点击"导入"')

doc.add_heading('6.1 关闭域名校验（开发环境必须）', level=2)
step(1, '点击开发者工具右上角"详情"')
step(2, '切换到"本地设置"标签页')
step(3, '勾选"不校验合法域名、web-view(业务域名)、TLS版本以及HTTPS证书"')
tip('这一步非常重要！不勾选的话小程序无法连接本地后端')

doc.add_heading('6.2 确认后端地址', level=2)
doc.add_paragraph('在开发者工具的文件树中打开 app.js，确认 baseUrl 为：')
doc.add_paragraph("    baseUrl: 'http://localhost:8080'")
doc.add_paragraph('如果后端部署在其他电脑上，改成对应的 IP 地址')

doc.add_heading('6.3 运行小程序', level=2)
step(1, '点击工具栏的"编译"按钮')
step(2, '模拟器中会显示小程序首页')
step(3, '测试登录：用户名 student1，密码 123456')
doc.add_page_break()

# ========== 七、答辩演示操作指南 ==========
doc.add_heading('七、答辩演示操作指南（附录屏建议）', level=1)
doc.add_paragraph('本章节将详细指导你在毕业设计答辩时如何向老师演示这个项目。')

doc.add_heading('7.1 演示前准备工作', level=2)
doc.add_paragraph('答辩前至少提前 30 分钟完成以下准备：')
doc.add_paragraph('1. 确认所有软件都已安装并可正常使用')
doc.add_paragraph('2. 按照第四步启动后端服务（IDEA 中运行 LearningPlatformApplication）')
doc.add_paragraph('3. 按照第五步启动后台管理系统（npm start）')
doc.add_paragraph('4. 按照第六步打开微信开发者工具导入小程序项目')
doc.add_paragraph('5. 打开浏览器访问 http://localhost:3000 确认后台可用')
doc.add_paragraph('6. 在开发者工具模拟器中确认小程序首页正常显示')
tip('建议在答辩教室的电脑上提前部署一遍，确保环境没有问题')

doc.add_heading('7.2 录屏工具推荐', level=2)
doc.add_paragraph('如果需要录屏演示（答辩时播放录屏视频），推荐以下工具：')
doc.add_paragraph('• Windows 自带录屏：按 Win+G 打开 Xbox Game Bar，点击录制按钮')
doc.add_paragraph('• OBS Studio（免费）：https://obsproject.com/ 专业录屏工具')
doc.add_paragraph('• Bandicam：https://www.bandicam.cn/ 简单易用的录屏软件')
doc.add_paragraph()
doc.add_paragraph('录屏建议：')
doc.add_paragraph('• 分辨率设为 1920×1080（全高清）')
doc.add_paragraph('• 录制时把鼠标操作放慢，方便老师看清')
doc.add_paragraph('• 每个功能模块录制一段，后期可以按需播放')

doc.add_heading('7.3 具体演示流程（建议按此顺序操作）', level=2)
doc.add_paragraph('以下是建议的答辩演示顺序，从整体到细节，逻辑清晰：')
doc.add_paragraph()

doc.add_heading('第一部分：介绍项目架构（约 2 分钟）', level=3)
doc.add_paragraph('口述要点：')
doc.add_paragraph('"本项目采用前后端分离的三端架构，后端使用 Spring Boot 2.7 + MySQL + Redis，管理端使用 React + Ant Design，用户端是微信小程序原生开发。三端通过 RESTful API 通信，使用 JWT 进行用户认证。"')
doc.add_paragraph()
doc.add_paragraph('可以打开 IDEA 展示后端代码结构，简单指出 controller、entity、repository 等分层。')

doc.add_heading('第二部分：演示微信小程序（约 5-8 分钟）', level=3)
doc.add_paragraph('这是演示的重点，按以下顺序操作：')
doc.add_paragraph()

doc.add_paragraph('① 首页展示')
doc.add_paragraph('   - 展示首页轮播图、分类导航、推荐课程列表')
doc.add_paragraph('   - 向下滚动展示"触底加载更多"功能')
doc.add_paragraph('   - 下拉刷新功能演示')
doc.add_paragraph()

doc.add_paragraph('② 用户登录')
doc.add_paragraph('   - 点击"我的"Tab 进入个人中心')
doc.add_paragraph('   - 点击"登录"按钮')
doc.add_paragraph('   - 登录成功后展示个人信息')
doc.add_paragraph('   - 口述："系统使用 JWT Token 认证，登录后 Token 存储在本地 Storage 中"')
doc.add_paragraph()

doc.add_paragraph('③ 课程浏览与搜索')
doc.add_paragraph('   - 点击"课程"Tab 进入课程列表')
doc.add_paragraph('   - 演示分类筛选：点击不同分类切换课程')
doc.add_paragraph('   - 演示搜索功能：输入关键词搜索课程')
doc.add_paragraph('   - 点击某个课程进入详情页')
doc.add_paragraph()

doc.add_paragraph('④ 课程详情与报名')
doc.add_paragraph('   - 展示课程封面、讲师信息、课程简介、价格')
doc.add_paragraph('   - 点击"立即报名"创建订单')
doc.add_paragraph('   - 展示订单创建成功提示')
doc.add_paragraph('   - 口述："这里模拟了下单流程，实际部署可对接微信支付"')
doc.add_paragraph()

doc.add_paragraph('⑤ 课表功能（特色功能）')
doc.add_paragraph('   - 点击"课表"Tab')
doc.add_paragraph('   - 展示周视图课表')
doc.add_paragraph('   - 演示切换不同周次')
doc.add_paragraph('   - 口述："课表模块支持时间冲突检测，同一时段不能安排两门课"')
doc.add_paragraph()

doc.add_paragraph('⑥ 论坛功能')
doc.add_paragraph('   - 点击"论坛"Tab')
doc.add_paragraph('   - 浏览帖子列表，展示浏览量（Redis 缓存计数）')
doc.add_paragraph('   - 点击某个帖子查看详情和回复')
doc.add_paragraph('   - 演示发帖功能')
doc.add_paragraph('   - 口述："浏览量使用 Redis 缓存计数，减少数据库压力"')
doc.add_paragraph()

doc.add_paragraph('⑦ 个人中心')
doc.add_paragraph('   - 展示"我的课程"列表')
doc.add_paragraph('   - 展示"我的订单"')
doc.add_paragraph('   - 展示"我的帖子"')

doc.add_heading('第三部分：演示后台管理系统（约 3-5 分钟）', level=3)
doc.add_paragraph('切换到浏览器，打开 http://localhost:3000：')
doc.add_paragraph()
doc.add_paragraph('① 用 admin / admin123 登录')
doc.add_paragraph('② 展示数据概览 Dashboard 的统计数据')
doc.add_paragraph('③ 进入"课程管理"，演示新增课程（填表单、提交）')
doc.add_paragraph('④ 进入"用户管理"，展示用户列表和角色管理')
doc.add_paragraph('⑤ 进入"论坛管理"，展示帖子列表管理')
doc.add_paragraph('⑥ 口述："后台使用 React 18 + Ant Design 5 组件库，所有操作都通过 RESTful API 与后端通信"')

doc.add_heading('第四部分：技术亮点总结（约 1-2 分钟）', level=3)
doc.add_paragraph('答辩时可以重点提到以下技术亮点：')
doc.add_paragraph('1. 前后端分离架构：三端独立开发部署，通过 API 通信')
doc.add_paragraph('2. JWT 认证：无状态令牌认证，安全可靠')
doc.add_paragraph('3. Redis 缓存：论坛浏览量使用 Redis 缓存，提升性能')
doc.add_paragraph('4. 课表模块：周视图展示 + 时间冲突检测算法')
doc.add_paragraph('5. JPA 自动建表：通过实体类自动生成数据库表结构')
doc.add_paragraph('6. 统一响应封装：后端使用 Result 类统一 API 响应格式')

doc.add_heading('7.4 答辩常见问题预备', level=2)
doc.add_paragraph('老师可能会问的问题以及建议回答：')
doc.add_paragraph()
doc.add_paragraph('Q: 项目用了什么技术栈？')
doc.add_paragraph('A: 后端用 Spring Boot 2.7 + JPA + MySQL 8.0 + Redis，前端小程序用微信原生框架，管理后台用 React 18 + Ant Design 5。')
doc.add_paragraph()
doc.add_paragraph('Q: 用户认证是怎么实现的？')
doc.add_paragraph('A: 使用 JWT（JSON Web Token）方式。用户登录后，后端生成一个加密的 Token 返回给前端，前端每次请求时在 Header 中携带这个 Token，后端验证 Token 的有效性来确认用户身份。')
doc.add_paragraph()
doc.add_paragraph('Q: 数据库设计了哪些表？')
doc.add_paragraph('A: 主要有 9 张表：用户表、教师表、课程表、分类表、评价表、订单表、课表表、论坛主题帖表、论坛回复表。使用 JPA 的自动建表功能。')
doc.add_paragraph()
doc.add_paragraph('Q: Redis 在项目中的作用？')
doc.add_paragraph('A: 主要用于缓存论坛帖子的浏览量。每次用户浏览帖子时先更新 Redis 中的计数，避免频繁写入数据库，提升了系统性能。')
doc.add_paragraph()
doc.add_paragraph('Q: 前后端是怎么通信的？')
doc.add_paragraph('A: 通过 RESTful API 通信。小程序使用 wx.request 发送 HTTP 请求，管理后台使用 Axios 库发送请求。所有接口统一返回 {code, msg, data} 格式。')
doc.add_page_break()

# ========== 八、小程序代码框架说明 ==========
doc.add_heading('八、小程序代码框架说明（每个文件的作用）', level=1)
doc.add_paragraph('以下是微信小程序端（miniprogram 目录）的完整代码结构和每个文件的作用介绍：')

doc.add_heading('8.1 全局配置文件', level=2)
add_table(
    ['文件名', '作用说明'],
    [
        ['app.js', '小程序全局逻辑入口。定义了 globalData（全局数据），包括 baseUrl（后端地址）、token（登录令牌）、userInfo（用户信息）。onLaunch 生命周期中从本地缓存恢复登录状态。'],
        ['app.json', '小程序全局配置文件。定义了所有页面路径（pages 数组）、顶部导航栏样式（主题色 #2DB57B）、底部 TabBar（首页/课程/课表/论坛/我的 五个标签页）。'],
        ['app.wxss', '小程序全局样式文件，类似 CSS。定义了全局通用的样式类，如字体、颜色、间距等。'],
        ['project.config.json', '微信开发者工具的项目配置，包含 AppID 和编译选项等。'],
        ['sitemap.json', '小程序搜索索引配置，控制哪些页面可以被微信搜索到。'],
    ]
)

doc.add_heading('8.2 工具模块（utils 目录）', level=2)
add_table(
    ['文件名', '作用说明'],
    [
        ['utils/request.js', '网络请求封装工具。封装了 wx.request，提供 get/post/put/del 四个方法。自动在请求头中携带 JWT Token 进行认证。处理 401 未授权错误时自动清除登录状态。所有页面的网络请求都通过这个工具发送。'],
    ]
)

doc.add_heading('8.3 页面文件（pages 目录）', level=2)
doc.add_paragraph('每个页面由 4 个同名文件组成：.js（逻辑）、.wxml（页面结构，类似HTML）、.wxss（样式，类似CSS）、.json（页面配置）')
doc.add_paragraph()

doc.add_heading('首页 pages/index/', level=3)
add_table(
    ['文件', '作用说明'],
    [
        ['index.js', '首页逻辑：加载课程分类列表（loadCategories）、加载推荐课程列表（loadCourses，支持分页加载）、检查登录状态、触底加载更多、下拉刷新。还包含轮播图数据（banners）和一键登录入口。'],
        ['index.wxml', '首页页面结构：顶部轮播图区域、分类导航图标区、推荐课程卡片列表。使用 wx:for 循环渲染课程列表。'],
        ['index.wxss', '首页样式：轮播图尺寸、分类图标布局（flex 横向排列）、课程卡片的阴影和圆角样式。'],
        ['index.json', '首页配置：导航栏标题"在线学习平台"，启用下拉刷新。'],
    ]
)

doc.add_heading('课程列表页 pages/course/list/', level=3)
add_table(
    ['文件', '作用说明'],
    [
        ['list.js', '课程列表逻辑：加载分类（含"全部"选项）、按分类筛选课程、关键词搜索、分页加载。selectCategory 切换分类、onSearch 执行搜索、触底加载更多。'],
        ['list.wxml', '页面结构：顶部搜索框、分类标签横向滚动区、课程卡片列表。'],
        ['list.wxss', '样式：搜索框、分类标签（选中高亮为绿色 #2DB57B）、课程卡片。'],
        ['list.json', '页面配置：标题"全部课程"。'],
    ]
)

doc.add_heading('课程详情页 pages/course/detail/', level=3)
add_table(
    ['文件', '作用说明'],
    [
        ['detail.js', '课程详情逻辑：根据课程 ID 加载详情（讲师信息、评价列表）、报名下单（createOrder）、提交评价。显示课程封面、简介、价格、学员数等。'],
        ['detail.wxml', '页面结构：课程封面大图、课程信息区、讲师介绍区、课程评价列表、底部"立即报名"按钮。'],
        ['detail.wxss', '样式：封面图全宽、评分星级、价格高亮、报名按钮固定底部。'],
        ['detail.json', '页面配置：标题"课程详情"。'],
    ]
)

doc.add_heading('课表页 pages/schedule/', level=3)
add_table(
    ['文件', '作用说明'],
    [
        ['schedule.js', '课表逻辑：加载本周课表数据、周次切换、显示今日课程高亮。支持按周查看课程安排，包含星期和时间段映射。'],
        ['schedule.wxml', '页面结构：周次切换区域、星期标题行、课程时间格子（周一到周日 × 时间段）。'],
        ['schedule.wxss', '样式：课表格子布局（类似真实课表）、今日高亮、课程块颜色标记。'],
        ['schedule.json', '页面配置：标题"我的课表"。'],
    ]
)

doc.add_heading('论坛首页 pages/forum/index/', level=3)
add_table(
    ['文件', '作用说明'],
    [
        ['index.js', '论坛首页逻辑：加载帖子列表（分页）、发帖弹窗、提交新帖子。显示每个帖子的标题、作者、浏览量、回复数。'],
        ['index.wxml', '页面结构：帖子列表（标题+摘要+统计数据）、右下角悬浮"发帖"按钮、发帖弹窗（标题+内容输入框）。'],
        ['index.wxss', '样式：帖子卡片、统计数据（浏览量/回复数图标）、悬浮按钮。'],
        ['index.json', '页面配置：标题"学习论坛"。'],
    ]
)

doc.add_heading('帖子详情页 pages/forum/detail/', level=3)
add_table(
    ['文件', '作用说明'],
    [
        ['detail.js', '帖子详情逻辑：加载帖子内容和回复列表、提交回复。每次进入时更新浏览量（通过 Redis 缓存计数）。'],
        ['detail.wxml', '页面结构：帖子标题+正文+作者信息、回复列表、底部回复输入框。'],
        ['detail.wxss', '样式：正文排版、回复气泡、回复输入区域。'],
        ['detail.json', '页面配置：标题"帖子详情"。'],
    ]
)

doc.add_heading('个人中心页 pages/profile/', level=3)
add_table(
    ['文件', '作用说明'],
    [
        ['profile.js', '个人中心逻辑：检查登录状态、加载我的课程/订单/帖子数据、登录/退出操作。提供菜单项（我的订单/我的帖子/优惠券/设置）的点击跳转。'],
        ['profile.wxml', '页面结构：用户头像+昵称区、我的课程横向卡片、功能菜单列表、订单/帖子展开列表。未登录时显示登录入口。'],
        ['profile.wxss', '样式：头像圆形、菜单项列表、课程卡片横向滚动。'],
        ['profile.json', '页面配置：标题"个人中心"。'],
    ]
)

doc.add_heading('8.4 其他目录', level=2)
add_table(
    ['目录', '作用说明'],
    [
        ['components/', '公共组件目录。存放可复用的自定义组件。'],
        ['images/', '图片资源目录。存放底部 TabBar 的图标（首页/课程/课表/论坛/我的 的选中和未选中状态图标）。'],
    ]
)
doc.add_page_break()

# ========== 九、后端代码框架说明 ==========
doc.add_heading('九、后端代码框架说明', level=1)
doc.add_paragraph('后端代码位于 backend/src/main/java/com/learn/platform/ 目录下，采用经典的 MVC 分层架构：')

doc.add_heading('9.1 分层结构', level=2)
add_table(
    ['层', '目录', '作用'],
    [
        ['主启动类', 'LearningPlatformApplication.java', 'Spring Boot 入口，启动整个后端服务'],
        ['控制器层', 'controller/', '接收前端 HTTP 请求，调用业务逻辑，返回响应'],
        ['实体层', 'entity/', '定义数据库表对应的 Java 类（每个类对应一张表）'],
        ['数据访问层', 'repository/', 'JPA 数据仓库，负责数据库的增删改查操作'],
        ['工具层', 'util/', '通用工具类（如 JWT Token 生成和验证）'],
        ['公共层', 'common/', '统一响应封装类 Result（code + msg + data）'],
        ['配置层', 'config/', '跨域配置 CorsConfig、数据初始化 DataInitializer'],
    ]
)

doc.add_heading('9.2 Controller 控制器说明', level=2)
add_table(
    ['文件', '负责模块', '主要接口'],
    [
        ['UserController.java', '用户认证', '登录、注册、获取个人信息、微信登录'],
        ['CourseController.java', '课程功能', '课程列表、课程详情、分类列表、课程评价、我的课程'],
        ['OrderController.java', '订单功能', '创建订单、支付、取消、我的订单列表'],
        ['ScheduleController.java', '课表功能', '添加课程到课表、获取我的课表、时间冲突检测'],
        ['ForumController.java', '论坛功能', '帖子列表、发帖、帖子详情、回复帖子'],
        ['AdminController.java', '后台管理', '数据概览统计、课程/用户/分类/论坛的CRUD管理'],
    ]
)

doc.add_heading('9.3 Entity 实体类说明', level=2)
add_table(
    ['文件', '对应数据表', '主要字段'],
    [
        ['User.java', 'users', 'id, username, password, nickname, avatar, role(学生/教师/管理员)'],
        ['Teacher.java', 'teachers', 'id, user_id, name, title, intro, specialty'],
        ['Course.java', 'courses', 'id, title, description, price, teacher_id, category_id, type(录播/直播)'],
        ['Category.java', 'categories', 'id, name, icon, sort_order'],
        ['CourseEvaluation.java', 'course_evaluations', 'id, course_id, user_id, score, content'],
        ['UserOrder.java', 'user_orders', 'id, user_id, course_id, order_no, amount, status'],
        ['Schedule.java', 'schedules', 'id, user_id, course_id, day_of_week, start_time, end_time'],
        ['ThemePost.java', 'theme_posts', 'id, user_id, title, content, view_count, reply_count'],
        ['ReplyPost.java', 'reply_posts', 'id, theme_id, user_id, content'],
    ]
)

doc.add_heading('9.4 配置文件', level=2)
doc.add_paragraph('application.yml 位于 src/main/resources/ 目录，主要配置项：')
doc.add_paragraph('• server.port: 8080 — 服务端口')
doc.add_paragraph('• spring.datasource — MySQL 数据库连接（地址、用户名、密码）')
doc.add_paragraph('• spring.jpa.ddl-auto: update — JPA 自动建表模式（启动时自动创建/更新表结构）')
doc.add_paragraph('• spring.redis — Redis 连接配置（地址和端口）')
doc.add_paragraph('• jwt.secret — JWT Token 加密密钥')
doc.add_paragraph('• jwt.expiration — Token 过期时间（毫秒，默认 24 小时）')
doc.add_page_break()

# ========== 十、数据库设计说明 ==========
doc.add_heading('十、数据库设计说明', level=1)
doc.add_paragraph('系统共有 9 张核心数据表，以下是各表的说明和关系：')

add_table(
    ['表名', '中文名', '说明'],
    [
        ['users', '用户表', '存储所有用户信息，通过 role 字段区分学生/教师/管理员'],
        ['teachers', '教师表', '教师详细信息，与用户表一对一关联'],
        ['categories', '课程分类表', '如编程开发、考研辅导、语言学习等'],
        ['courses', '课程表', '课程详细信息，关联教师和分类'],
        ['course_evaluations', '评价表', '学生对课程的评分和评价内容'],
        ['user_orders', '订单表', '课程报名/购买订单，包含订单状态流转'],
        ['schedules', '课表表', '学生的课程时间安排'],
        ['theme_posts', '论坛主题帖', '论坛发帖记录'],
        ['reply_posts', '论坛回复', '帖子的回复记录'],
    ]
)

doc.add_heading('表关系', level=2)
doc.add_paragraph('• 一个教师 → 对应一个用户（教师是用户的子集）')
doc.add_paragraph('• 一个教师 → 可以有多门课程')
doc.add_paragraph('• 一门课程 → 属于一个分类')
doc.add_paragraph('• 一个学生 → 可以有多个订单、多条课表、多个评价、多个帖子')
doc.add_page_break()

# ========== 十一、示例账号汇总 ==========
doc.add_heading('十一、示例账号汇总', level=1)
doc.add_paragraph('系统首次启动时会自动创建以下测试账号（由 DataInitializer 类自动初始化）：')
add_table(
    ['角色', '用户名', '密码', '使用场景'],
    [
        ['管理员', 'admin', 'admin123', '后台管理系统登录（http://localhost:3000）'],
        ['教师', 'teacher1', '123456', '小程序端教师账号'],
        ['教师', 'teacher2', '123456', '小程序端教师账号'],
        ['教师', 'teacher3', '123456', '小程序端教师账号'],
        ['学生', 'student1', '123456', '小程序端学生账号（推荐演示用）'],
        ['学生', 'student2', '123456', '小程序端学生账号'],
        ['学生', 'student3', '123456', '小程序端学生账号'],
    ]
)
doc.add_page_break()

# ========== 十二、常见问题排查 ==========
doc.add_heading('十二、常见问题排查（FAQ）', level=1)

problems = [
    ('Maven 下载依赖失败', '检查 settings.xml 中的阿里云镜像配置，确保网络正常。也可在 IDEA 中右键 pom.xml → Maven → Reload Project 重新下载。'),
    ('MySQL 连接失败', '① 确认 MySQL 服务已启动（任务管理器 → 服务 → MySQL80）\n② 确认密码正确（application.yml 中的 password 是否与 MySQL 密码一致）\n③ 确认数据库已创建（mysql -u root -p 后执行 SHOW DATABASES 查看）'),
    ('Redis 连接失败', '① 确认 Redis 服务已启动（任务管理器 → 服务 → Redis）\n② 命令提示符执行 redis-cli ping，应返回 PONG'),
    ('后端端口被占用', '修改 application.yml 中 server.port 为其他端口（如 8081），同时修改小程序 app.js 中的 baseUrl 和 admin 的 API 地址'),
    ('小程序网络请求失败', '① 确认后端已启动\n② 确认已勾选"不校验合法域名"\n③ 确认 app.js 中 baseUrl 地址正确'),
    ('npm install 报错', '删除 node_modules 文件夹和 package-lock.json 文件，重新执行 npm install'),
    ('IDEA 提示 JDK 版本不对', 'File → Project Structure → Project → Project SDK 选择 JDK 11'),
    ('后台管理登录后白屏', '确认后端服务是否正常运行，检查浏览器开发者工具（F12）的 Console 和 Network 是否有报错'),
]

for i, (q, a) in enumerate(problems, 1):
    p = doc.add_paragraph()
    r = p.add_run(f'问题 {i}：{q}')
    r.bold = True
    r.font.size = Pt(12)
    doc.add_paragraph(f'解决方案：{a}')
    doc.add_paragraph()

output_path = os.path.join(
    r'F:\26dan\基于微信小程序的在线学习平台的设计与实现',
    '在线学习平台-项目部署与使用指导手册.docx'
)
doc.save(output_path)
print(f'文档已生成：{output_path}')
