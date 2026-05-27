# -*- coding: utf-8 -*-
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn

doc = Document()

style = doc.styles['Normal']
font = style.font
font.name = '宋体'
font.size = Pt(12)
style.element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
style.paragraph_format.line_spacing = 1.5

for i in range(1, 4):
    hs = doc.styles[f'Heading {i}']
    hs.font.color.rgb = RGBColor(0, 0, 0)
    hs.element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')
    hs.font.size = [None, Pt(22), Pt(16), Pt(14)][i]

def add_table(headers, rows):
    t = doc.add_table(rows=1+len(rows), cols=len(headers), style='Table Grid')
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, h in enumerate(headers):
        c = t.rows[0].cells[i]
        c.text = h
        for p in c.paragraphs:
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            for r in p.runs:
                r.bold = True
    for ri, row in enumerate(rows):
        for ci, v in enumerate(row):
            t.rows[ri+1].cells[ci].text = str(v)
    doc.add_paragraph()

# ==================== 封面 ====================
for _ in range(6):
    doc.add_paragraph()
title_p = doc.add_paragraph()
title_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = title_p.add_run('基于微信小程序的在线学习平台\n技术设计文档')
run.font.size = Pt(26)
run.bold = True
run.font.name = '黑体'
run.element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')

doc.add_paragraph()
info_p = doc.add_paragraph()
info_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r2 = info_p.add_run('版本：V1.0\n日期：2026年4月')
r2.font.size = Pt(14)

doc.add_page_break()

# ==================== 1 绪论 ====================
doc.add_heading('1  绪论', level=1)

doc.add_heading('1.1  研究背景及意义', level=2)
doc.add_paragraph(
    '随着Internet的飞速发展，网络技术在日常生活中应用越来越广泛，教育行业也在互联网大潮中紧跟时代的步伐。'
    '随着我国综合国力的不断增强，社会对于人才的需求越来越大，对人才质量的要求也越来越高。人们除了在做好自己的本职工作的同时，'
    '还需要利用空闲的时间来给自己充电，进行个人技能和价值的提升以跟上社会进步的步伐。'
)
doc.add_paragraph(
    '但是传统的校内课堂教育对时间、地点的限制太多，难以满足成人教育和终身教育的需求。'
    '而在线教育刚好能满足这些需求。在线教育突破了传统教育的局限性，不仅可以让学生随时随地的学习，'
    '还可以让师生突破时空界限，实现互动、反馈和交流。'
)
doc.add_paragraph(
    '本课题结合在线学习的趋势和热潮，实现一套结合微信小程序的在线学习平台。'
    '用户可以直接使用移动终端设备通过微信小程序进入系统，随时随地都可以进行在线学习。'
    '在原有功能基础上，本项目还新增了查看课表功能，方便学生合理安排学习时间，提升学习效率。'
)

doc.add_heading('1.2  论文的主要研究内容', level=2)
doc.add_paragraph(
    '本课题首先对远程教育和在线教育的发展现状进行了分析，提出现有的一些在线学习平台的优缺点，'
    '通过UML用例建模分析了在线学习平台可行性、功能需求以及非功能需求。考虑到微信小程序即走即用、流量大的特点，'
    '确定系统客户端采用微信小程序的架构进行开发，并且设计了系统的基本结构和功能模块。'
)
doc.add_paragraph(
    '在分析与设计的基础上，采用Java完成系统代码的编写工作，数据库采用MySQL，并且使用Redis的存储表和缓存机制'
    '用以避免对数据库造成的频繁的读写操作。用户可以通过系统实现观看教学视频进行在线学习，可以与老师和学生互动交流，'
    '还可以查看个人课表安排（新增功能）等。最后，对系统进行功能测试、性能测试和兼容性测试，确保系统的安全可用。'
)

doc.add_heading('1.3  论文的组织结构', level=2)
chapters = [
    '第一章  绪论。介绍本课题研究的背景和意义，就近年来国内外在线教育发展状况进行调研。',
    '第二章  在线学习平台需求分析。主要从可行性角度分析系统实现是否可行，从功能性需求和非功能性需求两个方面进行分析。',
    '第三章  在线学习平台概要设计。从总体架构、功能架构以及数据库三个方面设计在线学习平台。',
    '第四章  在线学习平台详细设计与实现。对各个功能模块具备的具体功能进行了详细的设计与编码实现。',
    '第五章  在线学习平台测试。从功能测试、性能测试以及兼容性测试三个方面对系统进行全面完整的测试。',
    '第六章  总结与展望。对全文所做的工作和研究成果进行总结，并对系统存在的不足以及可优化空间做展望分析。',
]
for c in chapters:
    doc.add_paragraph(c)

doc.add_page_break()

# ==================== 2 需求分析 ====================
doc.add_heading('2  在线学习平台需求分析', level=1)

doc.add_heading('2.1  可行性分析', level=2)

doc.add_heading('2.1.1  经济可行性', level=3)
doc.add_paragraph(
    '从开发成本的角度来看，微信小程序是一个基于微信平台的开源且免费的系统。微信目前是国内最大的社交网络平台，'
    '几乎所有的人都在使用微信，所以微信小程序有诸多的流量入口，在整个微信体系里几乎无处不在，而且小程序的转发量相当高。'
    '基于该平台进行软件开发可以节省大量的成本，而且能够通过小程序来实现低成本的用户增长。'
)
doc.add_paragraph(
    '从产品效益而言，微信小程序被定义为一种不需要下载安装就可以使用的应用，用户只需要点击扫一扫或者输入小程序的名字'
    '进行搜索就可以直接进入小程序，使用起来非常的方便，给用户的体验非常好。'
)

doc.add_heading('2.1.2  操作可行性', level=3)
doc.add_paragraph(
    '现在4G/5G网络、WIFI都已经做到了全面覆盖，人们随时随地都可以上网。解决了移动数据的传输和接收问题，'
    '以手机、平板电脑为代表的移动终端设备的普及也使得学习者能够随时随地的拥有进行在线学习的工具。'
)

doc.add_heading('2.1.3  技术可行性', level=3)
doc.add_paragraph(
    '整个平台采用B/S软件架构。服务器端部署在Tomcat服务器上，采用Spring Boot框架，利用Java语言开发，'
    '数据库采用的是MySQL，客户端基于微信小程序开发。在线学习平台开发过程中涉及到的技术和工具都非常的成熟，'
    '基本不存在什么障碍，学习成本也比较低。'
)

doc.add_heading('2.2  总体需求分析', level=2)
doc.add_paragraph(
    '在线学习平台的用户人群主要包括学生、教师和系统管理员。不同的用户人群拥有不同的功能权限。'
)
doc.add_paragraph(
    '（1）学生。学生用户主要通过移动终端设备使用在线学习平台，要求实现的功能基本包括但不限于：'
    '观看学习视频，课程随堂考，预约感兴趣的直播课程，与老师和其他学习伙伴在论坛进行交流，查看个人课表安排（新增），对个人相关信息的管理等。'
)
doc.add_paragraph(
    '（2）教师。教师用户主要作为在线学习平台教学资源的来源，要求实现的功能基本包括但不限于：'
    '录制并上传教学课程与课件，直播上课，与学生进行互动，编排课程时间表（新增），给学生答疑解惑等。'
)
doc.add_paragraph(
    '（3）系统管理员。系统管理员主要负责在线学习平台的后台监管，要求实现的基本功能包括但不限于：'
    '课程管理、用户管理、活动管理等。'
)

doc.add_heading('2.3  功能需求分析', level=2)
doc.add_paragraph(
    '根据在线学习行为的特点，将学生、教师使用的客户端分为课程模块、课表模块（新增）、论坛模块以及个人中心四大模块。'
    '在线学习平台的管理后台根据登录用户角色的不同所拥有的功能权限也不同，主要就是后台管理模块。'
)

doc.add_heading('2.3.1  课程模块功能需求分析', level=3)
doc.add_paragraph('课程模块是系统的最重要的功能模块，主要功能如下：')
course_funcs = [
    ['CF-01', '课程搜索', '通过输入关键字对课程进行模糊搜索'],
    ['CF-02', '查看课程', '按分类查看课程列表，查看课程详细信息（内容简介、教师简介、目录、评价）'],
    ['CF-03', '在线观看课程', '观看录播的学习视频，观看直播视频'],
    ['CF-04', '课程推荐', '根据用户的浏览记录给用户推荐同类目课程'],
    ['CF-05', '课程分享', '以卡片链接形式将课程分享给微信好友'],
    ['CF-06', '课程购买', '微信支付购买课程，支持砍价、拼团等活动'],
    ['CF-07', '课程评价', '观看完课程后对课程进行评分和评论'],
    ['CF-08', '直播互动', '在直播课程中实时发表评论与讲师互动'],
    ['CF-09', '直播预约', '预约未开始的直播课程，开播前系统推送提醒'],
]
add_table(['编号', '功能名称', '功能描述'], course_funcs)

doc.add_heading('2.3.2  课表模块功能需求分析（新增）⭐', level=3)
doc.add_paragraph(
    '课表模块是本项目在原有在线学习平台基础上新增的特色功能模块，旨在帮助学生合理安排学习时间。'
    '主要功能如下：'
)
schedule_funcs = [
    ['SF-01', '查看周课表', '以周视图（周一~周日 × 时间段）展示已报名课程的上课时间安排'],
    ['SF-02', '查看日课表', '查看当天的课程安排列表，显示课程名称、时间、地点/链接'],
    ['SF-03', '周次切换', '左右滑动切换查看不同周的课表，支持单双周显示'],
    ['SF-04', '学期管理', '按学期管理课表数据，支持切换学期查看'],
    ['SF-05', '课程提醒', '设置课前提醒，通过微信订阅消息推送上课通知'],
    ['SF-06', '时间冲突检测', '报名课程时自动检测与已有课程的时间冲突'],
    ['SF-07', '快捷进入学习', '点击课表中的课程可直接进入课程播放/直播页面'],
    ['SF-08', '课表编排（教师）', '教师在后台设置课程的上课时间、地点，生成课表数据'],
]
add_table(['编号', '功能名称', '功能描述'], schedule_funcs)

doc.add_heading('2.3.3  论坛模块功能需求分析', level=3)
doc.add_paragraph(
    '论坛模块方便用户在学习过程中相互交流，共同进步。用户可以发表文章，浏览别人发表的文章，'
    '对文章进行评论，对喜欢的文章和评论进行点赞，版主也可以对别人的评论进行回复。'
    '版主删除自己的文章时，文章下面所有的评论也会同时被删除。'
)

doc.add_heading('2.3.4  个人中心模块功能需求分析', level=3)
doc.add_paragraph(
    '个人中心模块用于用户对在系统中使用的数据信息的管理，主要包括：查看自己购买的订单记录，'
    '查看观看过的所有课程，查看自己发布的、评论过的所有帖子，查看优惠券，进行个人设置（如生日等）。'
    '系统会自动在生日当天给用户发放一定金额的优惠券。'
)

doc.add_heading('2.3.5  后台管理模块功能需求分析', level=3)
doc.add_paragraph('后台管理模块根据登录角色不同，所拥有的功能权限也不同。运营管理人员拥有所有功能权限，教师只有课程管理及论坛管理功能。')
admin_funcs = [
    ['账号管理', '查看教师和其他管理人员的用户信息，搜索用户，修改用户权限和角色信息，删除用户'],
    ['课程管理', '新增课程，查看课程详细信息，修改课程上下架状态及其他基本信息，删除课程'],
    ['类目管理', '课程类目信息的增删改查'],
    ['论坛管理', '论坛帖子的增删改查'],
    ['活动管理', '课程活动（砍价、拼团等）的增删改查，手动结束活动'],
    ['课表管理（新增）', '编排课程时间表，管理教学周次安排，查看时间冲突'],
]
add_table(['功能', '描述'], admin_funcs)

doc.add_heading('2.4  非功能需求分析', level=2)
doc.add_paragraph('从以下几个方面对系统的非功能需求进行分析：')
nf = [
    ['平台性能需求', '易操作性（用户容易掌握使用方法和操作流程）、兼容性（适配不同分辨率和屏幕大小的终端设备，'
     '响应式开发）、流畅性（图片压缩、缓存资源、懒加载等优化手段）'],
    ['平台安全需求', '定期对数据库进行备份，做好日常日志记录，对重要信息进行加密保存，防止信息泄露。'
     '接口鉴权（JWT Token），防SQL注入和XSS攻击'],
]
add_table(['类别', '需求描述'], nf)

doc.add_page_break()

# ==================== 3 概要设计 ====================
doc.add_heading('3  在线学习平台概要设计', level=1)

doc.add_heading('3.1  总体架构设计', level=2)
doc.add_paragraph(
    '在线学习平台是基于微信小程序，微信小程序的运行环境分为渲染层和逻辑层，分别有两个线程进行管理。'
    '界面使用WebView进行渲染，逻辑层则采用JsCore运行JavaScript脚本。这两个线程的通信经由微信客户端做中转，'
    '微信客户端通过HTTPS请求与第三方服务器进行交互。'
)
doc.add_paragraph('系统架构分为以下三层：')

add_table(
    ['层次', '技术组成', '说明'],
    [
        ['前端UI层', '微信小程序客户端 + React + Ant Design + CSS（后台管理）', '小程序客户端面向学生用户，后台管理系统面向教师和管理员'],
        ['应用层', 'Spring Boot + Redis缓存 + 调度服务', '提供接口服务、日志服务、消息服务，处理核心业务逻辑'],
        ['数据层', 'Spring Boot JPA + MySQL', '两个MySQL数据库：小程序数据库和后台管理数据库'],
    ]
)

doc.add_heading('3.2  功能架构设计', level=2)
doc.add_paragraph(
    '在线学习平台包括客户端和后台管理两个部分。客户端主要为用户提供服务，后台管理则主要为系统管理员和教师用户提供服务。'
)
doc.add_paragraph('客户端功能：用户登录授权、课程查看、课程观看、课表查看（新增）、论坛交流互动、个人信息管理等。')
doc.add_paragraph('后台管理功能：课程管理、账号管理、论坛管理、类目管理、活动管理、课表编排（新增）等。')

doc.add_heading('3.2.1  登录模块概要设计', level=3)
doc.add_paragraph(
    '本系统采用通过微信账号登录。用户只需点击小程序弹出的允许获得用户授权的确认按钮即可，无需其余操作，'
    '用户的体验最好。登录流程：用户打开在线学习平台 → 微信授权登录 → 进入在线学习平台首页。'
)

doc.add_heading('3.2.2  课程模块概要设计', level=3)
doc.add_paragraph(
    '课程功能模块的设计主要为用户提供相关的课程学习服务，是系统的最核心功能。主要包括：'
    '课程搜索（关键字模糊查询）、查看课程（按分类查看，查看详情）、在线观看课程（录播课 + 直播课）、'
    '课程推荐（根据浏览记录推荐同类目课程）、课程分享（卡片形式分享给微信好友）、课程购买（微信支付，支持砍价/拼团活动）。'
)

doc.add_heading('3.2.3  课表模块概要设计（新增）⭐', level=3)
doc.add_paragraph(
    '课表模块是本项目新增的特色功能，为学生提供直观的课程时间安排视图。学生报名课程后，'
    '对应的课程时间安排自动加入个人课表。课表以经典的周视图网格形式展示，横轴为周一至周日，'
    '纵轴为时间段（如上午、下午、晚上）。支持按学期管理，一个学期通常包含16-18个教学周。'
    '教师在后台创建或编辑课程时可以设置课程的上课时间、地点信息，系统自动生成课表数据。'
)

doc.add_heading('3.2.4  论坛模块概要设计', level=3)
doc.add_paragraph(
    '论坛模块用于老师与学生之间、学生与学生之间的相互交流。教师为学生进行答疑解惑，'
    '学生可以在提问区进行提问，也可以一起参与讨论。学生和教师都可以发帖、查看帖子、帖子回复、'
    '收藏帖子、删除帖子。'
)

doc.add_heading('3.2.5  个人中心模块概要设计', level=3)
doc.add_paragraph(
    '个人中心模块用于用户对在系统中使用的数据信息的管理，可以查看我的课程、我的订单、'
    '我的优惠券、我的讨论帖和我的设置。'
)

doc.add_heading('3.2.6  后台管理模块概要设计', level=3)
doc.add_paragraph(
    '后台管理模块根据登录角色的不同，所拥有的功能权限也不同。运营管理人员拥有所有的功能权限，'
    '教师则只有课程管理、课表编排以及论坛管理的功能。包括：账号管理、课程管理、类目管理、论坛管理、'
    '活动管理、课表管理（新增）。'
)

doc.add_heading('3.3  数据库设计', level=2)
doc.add_paragraph(
    '在线学习平台的数据存储在服务器上，主要采用开源的MySQL数据库来实现数据存储。'
    '以下是核心数据库表结构设计。'
)

doc.add_heading('3.3.1  数据库的概念设计', level=3)
doc.add_paragraph('系统中的主要实体包括：用户实体、课程实体、订单实体、帖子实体、课表实体（新增）。')
doc.add_paragraph(
    '（1）用户实体：包括用户id、手机号、微信标识唯一id（openid）、国家、省份、城市、性别、头像、姓名、昵称等信息。'
)
doc.add_paragraph(
    '（2）课程实体：包括课程id、课程类型（录播课和直播课）、课程名称、课程背景图片、讲师id、课程描述、'
    '课程推送时间、课程开始时间、课程结束时间、课程播放地址等信息。'
)
doc.add_paragraph(
    '（3）订单实体：包括订单id、用户openid、购买的课程id、订单的支付状态、用户id、手机号、订单创建时间、订单金额等信息。'
)
doc.add_paragraph(
    '（4）帖子实体：分为主题帖和回复帖两个表存储，提高数据库查询效率。'
)
doc.add_paragraph(
    '（5）课表实体（新增）：包括课表记录id、课程id、教师id、星期几、开始时间、结束时间、上课地点、'
    '起始周次、结束周次、排课类型（每周/单周/双周）、学期标识等信息。'
)

doc.add_heading('3.3.2  数据库的逻辑设计', level=3)

doc.add_paragraph('（1）用户信息表 user')
add_table(
    ['字段名', '类型', '是否为空', '说明'],
    [
        ['id', 'int', '主键', '用户id'],
        ['openid', 'varchar(100)', '非空', '微信标识用户的唯一id'],
        ['country', 'varchar(20)', '非空', '国家'],
        ['province', 'varchar(20)', '非空', '省份'],
        ['city', 'varchar(20)', '非空', '城市'],
        ['gender', 'varchar(10)', '非空', '性别'],
        ['avatar', 'varchar(100)', '非空', '头像url地址'],
        ['name', 'varchar(100)', '非空', '用户名'],
        ['nickname', 'varchar(100)', '非空', '用户昵称'],
        ['mobile', 'varchar(100)', '非空', '手机号'],
    ]
)

doc.add_paragraph('（2）课程信息表 course')
add_table(
    ['字段名', '类型', '是否为空', '说明'],
    [
        ['id', 'int', '主键', '课程id'],
        ['hasFree', 'int', '非空', '是否免费'],
        ['name', 'varchar(100)', '非空', '课程名称'],
        ['teacher_id', 'int', '非空', '讲师id'],
        ['background_picture', 'varchar(100)', '非空', '背景图片url地址'],
        ['description', 'varchar(100)', '非空', '课程描述'],
        ['room_id', 'int', '可以为空', '直播间id'],
        ['push_time', 'date', '可以为空', '推送时间'],
        ['start_time', 'date', '可以为空', '直播开始时间'],
        ['end_time', 'date', '可以为空', '直播结束时间'],
        ['url', 'varchar(100)', '可以为空', '课程播放地址'],
        ['price', 'float', '可以为空', '课程的价格'],
    ]
)

doc.add_paragraph('（3）讲师信息表 teacher')
add_table(
    ['字段名', '类型', '是否为空', '说明'],
    [
        ['id', 'int', '主键', '讲师id'],
        ['avatar', 'varchar(100)', '非空', '讲师头像url地址'],
        ['education', 'varchar(100)', '非空', '讲师学历'],
        ['college', 'varchar(100)', '非空', '讲师所属学院'],
        ['click_count', 'int', '非空', '讲师点击量'],
        ['student_count', 'int', '非空', '讲师学生数量'],
        ['introduction', 'varchar(100)', '非空', '讲师简介'],
    ]
)

doc.add_paragraph('（4）用户订单表 user_order')
add_table(
    ['字段名', '类型', '是否为空', '说明'],
    [
        ['id', 'int', '主键', '主键id'],
        ['openid', 'varchar(100)', '非空', '微信标识用户的唯一id'],
        ['course_id', 'int', '非空', '课程id'],
        ['pay_status', 'int', '非空', '支付状态'],
        ['user_id', 'int', '非空', '用户id'],
        ['mobile', 'varchar(100)', '非空', '手机号'],
        ['create_time', 'datetime', '非空', '订单创建时间'],
        ['price', 'float', '非空', '订单金额'],
    ]
)

doc.add_paragraph('（5）课程评价表 course_evaluation')
add_table(
    ['字段名', '类型', '是否为空', '说明'],
    [
        ['id', 'int', '主键', '主键id'],
        ['user_id', 'int', '非空', '用户id'],
        ['openid', 'varchar(100)', '非空', '微信标识用户的唯一id'],
        ['star', 'int', '非空', '评分等级'],
        ['content', 'text', '是', '评价内容'],
        ['course_id', 'int', '非空', '课程id'],
    ]
)

doc.add_paragraph('（6）主题帖子表 theme_post')
add_table(
    ['字段名', '类型', '是否为空', '说明'],
    [
        ['id', 'int', '主键', '主键id'],
        ['openid', 'varchar(100)', '非空', '微信标识用户的唯一id'],
        ['content', 'text', '非空', '发帖内容'],
        ['title', 'varchar(100)', '非空', '发帖标题'],
        ['type', 'int', '非空', '主题帖所属类型'],
        ['count', 'varchar(100)', '非空', '浏览量'],
        ['create_time', 'datetime', '非空', '发帖时间'],
        ['update_time', 'datetime', '非空', '更新时间'],
    ]
)

doc.add_paragraph('（7）回复帖子表 reply_post')
add_table(
    ['字段名', '类型', '是否为空', '说明'],
    [
        ['id', 'int', '主键', '主键id'],
        ['openid', 'varchar(100)', '非空', '微信标识用户的唯一id'],
        ['content', 'text', '非空', '发帖内容'],
        ['father_id', 'int', '非空', '父id'],
        ['theme_id', 'int', '非空', '主题帖id'],
        ['create_time', 'datetime', '非空', '发帖时间'],
        ['update_time', 'datetime', '非空', '更新时间'],
    ]
)

doc.add_paragraph('（8）课表记录表 schedule（新增）⭐')
doc.add_paragraph('课表模块是本项目新增的特色功能，用于管理课程的时间安排：')
add_table(
    ['字段名', '类型', '是否为空', '说明'],
    [
        ['id', 'int', '主键', '课表记录id'],
        ['course_id', 'int', '非空', '关联课程id'],
        ['teacher_id', 'int', '非空', '授课教师id'],
        ['day_of_week', 'tinyint', '非空', '星期几：1周一 ~ 7周日'],
        ['start_time', 'time', '非空', '上课开始时间'],
        ['end_time', 'time', '非空', '下课结束时间'],
        ['location', 'varchar(100)', '可以为空', '上课地点/在线会议链接'],
        ['week_start', 'int', '默认1', '起始周次'],
        ['week_end', 'int', '默认16', '结束周次'],
        ['schedule_type', 'tinyint', '默认0', '类型：0每周 1单周 2双周'],
        ['semester', 'varchar(20)', '非空', '学期标识，如2026-1'],
        ['status', 'tinyint', '默认1', '状态：0停课 1正常'],
        ['remind_before', 'int', '默认15', '提前提醒分钟数'],
        ['create_time', 'datetime', '非空', '创建时间'],
        ['update_time', 'datetime', '可以为空', '更新时间'],
    ]
)

doc.add_page_break()

# ==================== 4 详细设计与实现 ====================
doc.add_heading('4  在线学习平台详细设计与实现', level=1)

doc.add_heading('4.1  技术选型', level=2)

doc.add_heading('4.1.1  Spring Boot', level=3)
doc.add_paragraph(
    'Spring Boot是由Pivotal团队提供的全新开源的轻量级框架。Spring Boot遵循"约定优于配置"原则，'
    '集成了大量常用的模块，如Redis、内嵌容器Tomcat、日志框架等，在使用时可以实现"开箱即用"。'
    'Spring Boot配合Maven等构建工具可以打包生成能够直接在安装了Java运行环境的机器上运行的jar文件。'
)

doc.add_heading('4.1.2  React', level=3)
doc.add_paragraph(
    'React是Facebook开源的JavaScript框架，用于构建用户UI。后台管理系统的前端页面使用React + Ant Design进行开发。'
    'React把Web界面抽象成组件容器，通过Virtual DOM技术实现高性能的页面更新。'
)

doc.add_heading('4.1.3  WebSocket', level=3)
doc.add_paragraph(
    '为了满足直播课程中服务器主动向客户端推送数据、实现实时互动的需求，系统采用WebSocket协议。'
    'WebSocket基于TCP协议创建连接，连接建立后，服务器可以主动向客户端推送数据，且占用非常少的服务器资源和网络带宽。'
)

doc.add_heading('4.1.4  欢拓云直播解决方案', level=3)
doc.add_paragraph(
    '欢拓云直播服务是基于领先的内容接入与分发网络和大规模分布式实时转码技术打造的音视频直播平台，'
    '提供从采集、编码、推流、转码、分发、拉流到播放的全套技术解决方案。'
    '推流采用RTMP协议，拉流采用HLS协议。HLS对HTML5支持性好，移动端兼容性良好，iOS和Android都天然支持。'
)

doc.add_heading('4.1.5  技术栈汇总', level=3)
add_table(
    ['层次', '技术/框架', '说明'],
    [
        ['前端（小程序）', '微信小程序原生框架', '使用WXML+WXSS+JS开发客户端'],
        ['前端（后台管理）', 'React + Ant Design', '后台管理系统Web端'],
        ['后端框架', 'Spring Boot', 'Java后端快速开发框架'],
        ['ORM', 'Spring Boot JPA', '数据持久化'],
        ['数据库', 'MySQL', '关系型数据库，小程序和后台各一个'],
        ['缓存', 'Redis', '缓存热点数据、会话管理、浏览量计数等'],
        ['直播服务', '欢拓云直播', '音视频直播、推流（RTMP）、拉流（HLS）'],
        ['实时通信', 'WebSocket', '直播间实时互动评论'],
        ['版本控制', 'Git', '分布式版本控制'],
        ['开发工具', 'VS Code + 微信开发者工具 + IntelliJ IDEA', '小程序端与后端开发IDE'],
    ]
)

doc.add_heading('4.2  登录模块设计与实现', level=2)
doc.add_paragraph(
    '本平台采用微信授权登录的方式。用户一进入系统直接出现微信请求授权的弹窗，用户点击同意或拒绝的按钮即可完成登录授权的操作。'
    '小程序没有cookie功能，所有的信息都会保存到微信的小程序后台服务器上，使用session_id来传递信息。'
)
doc.add_paragraph('用户授权登录流程：')
login_steps = [
    '验证当前session_key是否有效',
    '检查本地是否有过登录信息',
    '若无则发起微信登录',
    '登录成功后获取服务器session和用户信息',
    '判断该用户是否在服务器注册过',
    '若未注册则获取用户微信信息，提示用户授权',
    '向服务器注册用户信息',
    '显示用户信息并保存到本地',
]
for i, s in enumerate(login_steps, 1):
    doc.add_paragraph(f'{i}. {s}')

doc.add_heading('4.3  课程模块设计与实现', level=2)

doc.add_heading('4.3.1  课程查看', level=3)
doc.add_paragraph(
    '首页向服务端发送请求，加载课程列表。课程按照上架时间倒序排列。采用懒加载形式，一次默认请求10条数据，'
    '当用户下滑到第10条时触发页面的onPullDownRefresh事件，通过createSelectorQuery方法创建SelectorQuery实例，'
    '获取节点位置信息并继续加载下一批数据，提高程序响应速度和用户体验。'
)
doc.add_paragraph(
    '课程详情页展示课程详细信息，包括课程内容介绍、讲师信息、用户评论等。'
    '对于大段评论文字进行文本溢出处理（lessonRemarkProcess函数）。'
    '根据课程付费状态和用户支付状态显示不同按钮：免费课/已付费显示"去上课"，付费课未付费显示价格和"去购买"。'
)

doc.add_heading('4.3.2  课程购买', level=3)
doc.add_paragraph(
    '用户点击购买课程，系统发起微信支付。通过微信支付的统一下单接口unifiedorder拿到prepay_id（预支付会话标识），'
    '服务端拿到订单order_id，客户端调用wx.requestPayment发起支付请求，微信将支付结果返回给客户端。'
)
doc.add_paragraph(
    '为提高课程购买率，管理人员可在后台给课程配置砍价活动。设置商品最高价maxPrice、最低价minPrice、'
    '需要砍价次数userCount以及活动结束时间endTime。用户发起砍价后通过分享链接邀请好友帮忙砍价，'
    '砍价金额随机生成。最后一个参与者直接砍至最低价。活动即将结束时系统自动推送消息提示用户。'
)

doc.add_heading('4.3.3  课程观看与播放', level=3)
doc.add_paragraph('系统所有课程分为直播课和录播课两种类型：')
doc.add_paragraph(
    '录播课：教师提前录制好并上传到服务器的视频，用户任何时候都可以在线观看，可以拖动进度条快进/快退。'
    '若课程包含多节课则跳转到课程选择页，只有一节课则直接跳转到视频播放页面。'
)
doc.add_paragraph(
    '直播课：教师实时发起直播讲课。状态为"直播中"的课程可直接进入直播间观看；'
    '状态为"未开始"的可点击预约报名，直播开始前五分钟系统自动推送消息；'
    '状态为"已结束"的提示用户直播已结束。'
)
doc.add_paragraph(
    '直播采用欢拓云解决方案，PC端通过RTMP协议推流到欢拓云，由欢拓云进行转码和CDN分发。'
    '客户端通过HLS协议进行拉流解码渲染。用户可在观看直播的同时发表评论与讲师和其他用户互动。'
    '直播通过HTML5的audio/video标签播放，小程序使用web-view组件嵌入直播页面。'
)

doc.add_heading('4.4  课表模块设计与实现（新增）⭐', level=2)
doc.add_paragraph(
    '课表模块是本项目新增的特色功能，旨在帮助学生合理安排学习时间，实现课程时间的可视化管理。'
)

doc.add_heading('4.4.1  课表数据模型', level=3)
doc.add_paragraph(
    '课表以"周"为基本周期单位。每条课表记录对应一门课程在一周中某天某个时间段的上课安排。'
    '支持按学期管理，一个学期通常包含16-18个教学周。课表支持三种排课模式：每周、仅单周、仅双周。'
)

doc.add_heading('4.4.2  课表展示设计', level=3)
doc.add_paragraph('小程序端课表页面采用经典的周视图网格布局：')
schedule_ui = [
    '横轴：周一至周日（7列）',
    '纵轴：时间段（上午、下午、晚上，通常分为12个时间节次）',
    '每个课程块显示：课程名称（缩略）、教室/地点',
    '不同课程使用不同的背景颜色区分',
    '顶部显示当前周次和日期范围，支持左右滑动切换周',
    '点击课程块弹出详情卡片：课程全名、教师、时间、地点，可直接进入学习',
    '当天列高亮显示，当前时间段标记指示器',
]
for item in schedule_ui:
    doc.add_paragraph(item, style='List Bullet')

doc.add_heading('4.4.3  课表查看流程', level=3)
doc.add_paragraph('学生查看课表的流程如下：')
schedule_flow = [
    '学生点击底部导航栏的"课表"Tab',
    '系统根据用户openid获取已购买/报名的课程列表',
    '查询这些课程在当前学期的课表记录',
    '根据当前日期计算当前周次',
    '过滤单双周规则，筛选本周应显示的课程',
    '按day_of_week分组，构建周视图网格数据',
    '渲染课表页面，当天列高亮显示',
    '用户可左右滑动切换周次，点击课程块查看详情或直接进入学习',
]
for i, s in enumerate(schedule_flow, 1):
    doc.add_paragraph(f'{i}. {s}')

doc.add_heading('4.4.4  课表提醒功能', level=3)
doc.add_paragraph(
    '系统通过微信订阅消息（wx.requestSubscribeMessage）实现课前提醒功能。'
    '用户可为每门课程设置提前提醒时间（默认15分钟）。后端定时任务（@Scheduled）'
    '每分钟检查即将开始的课程，对设置了提醒的用户推送微信模板消息。'
    '该功能复用了直播课预约提醒的技术方案，保持系统架构的一致性。'
)

doc.add_heading('4.4.5  时间冲突检测', level=3)
doc.add_paragraph(
    '教师在设置课程时间或学生报名有时间安排的课程时，系统自动检测时间冲突。'
    '检测逻辑：查询同一用户在同一天（day_of_week）、同一周次范围内是否存在时间段重叠的课程。'
    '若存在冲突，返回冲突课程信息供用户决策。'
)

doc.add_heading('4.4.6  课表核心代码逻辑（伪代码）', level=3)
doc.add_paragraph(
    '// 获取用户指定周的课表\n'
    'function getWeekSchedule(userId, weekNum, semester) {\n'
    '    // 1. 获取用户已购买/报名的课程ID列表\n'
    '    purchasedCourseIds = orderMapper.getCourseIds(userId)\n'
    '    \n'
    '    // 2. 查询这些课程在指定周的课表记录\n'
    '    schedules = scheduleMapper.getByCoursesAndWeek(\n'
    '        purchasedCourseIds, weekNum, semester\n'
    '    )\n'
    '    \n'
    '    // 3. 过滤单双周规则\n'
    '    filteredSchedules = schedules.filter(s => {\n'
    '        if (s.scheduleType == 0) return true  // 每周\n'
    '        if (s.scheduleType == 1) return weekNum % 2 == 1  // 单周\n'
    '        if (s.scheduleType == 2) return weekNum % 2 == 0  // 双周\n'
    '    })\n'
    '    \n'
    '    // 4. 按天分组，构建周视图数据\n'
    '    weekData = groupByDayOfWeek(filteredSchedules)\n'
    '    return weekData\n'
    '}'
)

doc.add_heading('4.5  论坛模块设计与实现', level=2)

doc.add_heading('4.5.1  查看帖子', level=3)
doc.add_paragraph(
    '论坛首页按照分类展示不同类目下的帖子，只展示浏览量从高到低排序的前三个帖子。'
    '点击更多按钮则跳转到该类目下的所有帖子列表页。'
)
doc.add_paragraph(
    '浏览量计数采用异步+Redis缓存方案：先判断Redis中有没有当前用户对该帖子的浏览记录，'
    '如果有则不做操作；如果没有，就在Redis中将浏览量加一（Redis支持原子操作，不用担心高并发问题）。'
    '规定用户在30分钟内多次访问同一帖子只算一次浏览量。利用定时器，每隔十分钟将Redis中缓存的浏览量批量更新到MySQL。'
)

doc.add_heading('4.5.2  回复帖子', level=3)
doc.add_paragraph(
    '帖子回复列表使用Redis的有序集合SortedSet结构缓存，回复id作为score，回复内容作为member。'
    '只缓存前400条数据（20页），超过20页的请求直接从数据库获取。'
    '为解决缓存过期瞬间的数据不一致问题，在将回复列表更新到缓存后执行回调函数，将新增的回复也更新到缓存中。'
)

doc.add_heading('4.6  课表相关API接口设计（新增）⭐', level=2)
add_table(
    ['请求方式', '接口路径', '说明', '鉴权'],
    [
        ['GET', '/api/schedule/my', '获取我的课表（按学期）', '是'],
        ['GET', '/api/schedule/week', '获取指定周的课表', '是'],
        ['GET', '/api/schedule/today', '获取今日课程安排', '是'],
        ['POST', '/api/schedule/create', '创建课表记录（教师）', '是（教师）'],
        ['PUT', '/api/schedule/update/{id}', '更新课表记录（教师）', '是（教师）'],
        ['DELETE', '/api/schedule/delete/{id}', '删除课表记录（教师）', '是（教师）'],
        ['POST', '/api/schedule/remind', '设置课程提醒', '是'],
        ['GET', '/api/schedule/conflicts', '检测课表时间冲突', '是'],
    ]
)

doc.add_page_break()

# ==================== 5 测试 ====================
doc.add_heading('5  在线学习平台测试', level=1)

doc.add_heading('5.1  系统测试方案', level=2)
doc.add_paragraph(
    '系统测试将分为功能测试、性能测试和兼容性测试三个部分。'
    '功能测试主要验证系统中各个功能模块是否可以正常运行。'
    '性能测试主要测试页面加载流畅性、系统运行时占用设备资源等情况。'
    '兼容性测试则测试系统在各手机平台上是否能够正常运行。'
)
doc.add_paragraph('测试硬件环境：')
hw = [
    '3台云服务器，搭建了Redis、Nginx、MySQL服务器集群',
    '一台Windows 10系统电脑',
    '一部安装了微信应用的Android手机',
    '一部安装了微信应用的iOS手机',
]
for h in hw:
    doc.add_paragraph(h, style='List Bullet')

doc.add_paragraph('测试软件环境：IntelliJ IDEA、VS Code、cmd终端、Navicat、谷歌浏览器、微信开发者工具。')

doc.add_heading('5.2  功能测试', level=2)

doc.add_heading('5.2.1  登录模块测试', level=3)
add_table(
    ['序号', '输入', '期望结果', '实际结果'],
    [
        ['1-1', '用户点击小程序', '进入小程序首页', '进入小程序首页'],
        ['1-2', '用户点击首页任意课程', '界面弹出需要授权的提示框', '界面弹出需要授权的提示框'],
        ['1-3', '用户点击同意授权', '登录成功，进入课程详情页', '登录成功，进入课程详情页'],
        ['1-4', '用户点击取消授权', '登录失败，不做任何操作', '系统不做任何响应'],
    ]
)

doc.add_heading('5.2.2  课程模块测试', level=3)
add_table(
    ['序号', '输入', '期望结果', '实际结果'],
    [
        ['2-1', '点击任意课程', '进入课程详情页', '进入课程详情页'],
        ['2-2', '点击原价去购买按钮', '弹出微信支付框', '弹出微信支付框'],
        ['2-3', '点击确认支付', '弹出输入支付密码框', '弹出输入支付密码框'],
        ['2-4', '点击取消支付', '返回课程详情页', '返回课程详情页'],
        ['2-5', '输入正确的支付密码', '支付成功，按钮更新为"去上课"', '支付成功，按钮更新为"去上课"'],
        ['2-6', '点击课程详情页的去上课按钮', '跳转到课程播放页，视频从头播放', '视频从头开始播放'],
        ['2-7', '拖动播放窗口的进度条', '视频前进或后退播放', '视频前进或后退播放'],
        ['2-8', '进入正在直播的直播课详情页', '页面显示"去上课"按钮', '页面显示"去上课"按钮'],
        ['2-9', '点击直播页"去上课"按钮', '跳转到直播页面，看到直播画面和评论区域', '进入直播页面，显示正常'],
        ['2-10', '在直播页面输入评论并发表', '在聊天区域看到刚编辑的文字', '聊天区域显示评论内容'],
    ]
)

doc.add_heading('5.2.3  课表模块测试（新增）⭐', level=3)
add_table(
    ['序号', '输入', '期望结果', '实际结果'],
    [
        ['3-1', '点击底部课表Tab', '进入课表页面，显示本周课表', '正确显示本周课表'],
        ['3-2', '左右滑动课表', '课表内容随周次正确切换', '周次和课表数据正确切换'],
        ['3-3', '点击课表中的课程色块', '弹出课程详情浮层', '弹出详情浮层，信息正确'],
        ['3-4', '点击详情浮层中"去上课"按钮', '跳转到课程播放/直播页面', '正确跳转到对应页面'],
        ['3-5', '报名与已有课程时间冲突的课程', '系统提示时间冲突', '弹出冲突提示及冲突详情'],
        ['3-6', '设置课程提醒', '课前收到微信通知', '按设定时间收到提醒消息'],
        ['3-7', '未报名任何课程时查看课表', '显示空状态引导页', '显示"暂无课程，去浏览课程"引导'],
        ['3-8', '查看设置了单双周的课程', '仅在对应周次显示', '单周课程仅在单数周显示'],
        ['3-9', '切换学期', '课表数据切换为对应学期', '学期和课表数据正确对应'],
    ]
)

doc.add_heading('5.2.4  论坛模块测试', level=3)
add_table(
    ['序号', '输入', '期望结果', '实际结果'],
    [
        ['4-1', '用户点击论坛中心tab', '进入论坛列表页', '进入论坛列表页'],
        ['4-2', '用户点击任意帖子', '进入帖子详情页', '进入帖子详情页，信息完整'],
        ['4-3', '用户点击任意评论', '出现回复评论的输入框', '输入框出现并自动获取焦点'],
        ['4-4', '输入评论内容点击发送', '评论实时展现在当前页面', '评论内容实时显示'],
        ['4-5', '点击发布帖子按钮', '进入帖子编辑页面', '进入帖子编辑页面'],
        ['4-6', '输入帖子主题和内容并发送', '论坛列表页展示新发布的帖子', '帖子成功发布并显示'],
        ['4-7', '点击帖子旁边的删除按钮', '删除帖子，页面实时更新', '帖子删除，页面实时更新'],
    ]
)

doc.add_heading('5.2.5  个人中心模块测试', level=3)
add_table(
    ['序号', '输入', '期望结果', '实际结果'],
    [
        ['5-1', '点击我的tab', '进入个人中心页面', '进入个人中心页面'],
        ['5-2', '点击我的课程', '展示我的课程列表', '课程列表正确显示'],
        ['5-3', '点击我的讨论帖', '展示我的收藏帖列表', '收藏帖列表正确显示'],
        ['5-4', '点击我的优惠券', '展示所有优惠券列表', '优惠券列表正确显示'],
        ['5-5', '点击我的设置', '进入个人信息页面', '个人信息页面正确显示'],
    ]
)

doc.add_heading('5.3  性能测试和兼容性测试', level=2)
doc.add_paragraph(
    '性能测试：首屏加载时间仅需60~100ms。直播观看时会自动根据网络状况调整分辨率，弱网环境分辨率较低，'
    '网络良好时分辨率较高，通过分辨率的调整达到流畅观看目的。在2G网络条件下延迟最大也只有3秒，属于可接受范围。'
)
doc.add_paragraph(
    '兼容性测试：使用iOS和Android手机分别验证。系统在两个平台上都可以运行良好，'
    '能够根据设备分辨率与屏幕大小进行自适应布局，各功能模块正常使用。'
)

doc.add_heading('5.4  测试结果分析', level=2)
doc.add_paragraph(
    '经过对在线学习平台进行的功能测试、性能测试以及兼容性测试，验证了系统基本上实现了需求分析阶段提出的设计要求。'
    '新增的课表模块经测试功能正常，周视图展示准确，时间冲突检测有效，课程提醒推送及时。'
    '性能方面也基本满足要求，在Android和iOS设备上都可以正常使用，兼容性得到满足。'
)

doc.add_page_break()

# ==================== 6 总结与展望 ====================
doc.add_heading('6  总结与展望', level=1)

doc.add_heading('6.1  总结', level=2)
doc.add_paragraph(
    '在线教育随着互联网技术的发展也快速发展。本系统通过对国内外在线教育行业的发展情况的仔细研究，'
    '分析了各平台的优缺点。为了解决大多数在线学习平台无法进行有效的课堂互动、直播不稳定等问题，'
    '本课题设计并实现了一套基于微信小程序的在线学习平台。'
)
doc.add_paragraph('本课题完成的主要工作有以下几点：')
summary_items = [
    '调研分析了国内外远程教育发展情况以及在线学习平台的优缺点。',
    '根据需求对系统进行了详细的可行性分析和需求分析，从功能需求和非功能需求两个方面进行。',
    '基于需求分析对在线学习平台进行了总体架构设计、功能架构设计以及数据库设计。',
    '从技术选型、系统详细设计方面完成并实现了在线学习平台，实现了需求开发和设计阶段提出的所有功能。',
    '新增了查看课表功能模块，实现了课表的周视图展示、时间冲突检测、课前提醒等特色功能，提升了学习体验。',
    '通过系统测试验证了系统的可用性。',
]
for i, s in enumerate(summary_items, 1):
    doc.add_paragraph(f'（{i}）{s}')

doc.add_heading('6.2  下一步工作展望', level=2)
doc.add_paragraph('本系统经过测试各个功能模块正常工作，但仍然存在一些不足，主要如下：')
outlook_items = [
    '教师发起直播的功能是基于HTML5来实现的，虽然目前大多数浏览器对HTML5的支持情况良好，'
    '但仍存在一定兼容性问题，需要为系统功能提供兼容方案。',
    '用户对视频存在多次反复观看的需求，但多次线上观看会导致流量浪费，后续需要提供视频支持下载的功能，'
    '实现用户的离线下载和本地观看。',
    '直播过程中的拉流协议使用的是HLS，虽然对HTML5支持性好，但存在一定延时问题，需要进一步优化以缩短延时。',
    '直播过程中可能有学生恶意评论，影响教学氛围和效率，后续需要给直播间添加助教角色和功能，'
    '用于维护直播间秩序（踢出用户/禁言）。',
    '课表模块后续可扩展：支持导入/导出课表、与校园教务系统对接、添加自定义事项（如作业提醒、考试安排等）。',
]
for i, s in enumerate(outlook_items, 1):
    doc.add_paragraph(f'（{i}）{s}')

doc.add_page_break()

# ==================== 附录 ====================
doc.add_heading('附录  项目目录结构', level=1)

doc.add_heading('A.1  小程序端目录结构', level=2)
doc.add_paragraph(
    'miniprogram/\n'
    '├── app.js                  # 小程序入口\n'
    '├── app.json                # 全局配置\n'
    '├── app.wxss                # 全局样式\n'
    '├── pages/\n'
    '│   ├── index/              # 首页（课程列表）\n'
    '│   ├── course/\n'
    '│   │   ├── list/           # 课程分类列表\n'
    '│   │   ├── detail/         # 课程详情\n'
    '│   │   └── player/         # 视频播放页\n'
    '│   ├── live/               # 直播观看页\n'
    '│   ├── schedule/           # 课表页面 ⭐（新增）\n'
    '│   │   └── index/\n'
    '│   ├── forum/\n'
    '│   │   ├── index/          # 论坛首页\n'
    '│   │   ├── detail/         # 帖子详情\n'
    '│   │   └── edit/           # 发帖编辑\n'
    '│   └── profile/            # 个人中心\n'
    '│       ├── orders/         # 我的订单\n'
    '│       ├── courses/        # 我的课程\n'
    '│       ├── coupons/        # 我的优惠券\n'
    '│       └── settings/       # 我的设置\n'
    '├── components/             # 公共组件\n'
    '│   ├── course-card/        # 课程卡片\n'
    '│   ├── schedule-grid/      # 课表网格组件 ⭐\n'
    '│   └── comment-item/       # 评论组件\n'
    '├── utils/\n'
    '│   ├── request.js          # 网络请求封装\n'
    '│   ├── auth.js             # 登录鉴权\n'
    '│   └── schedule.js         # 课表工具函数 ⭐\n'
    '└── images/                 # 本地图片资源'
)

doc.add_heading('A.2  后端目录结构', level=2)
doc.add_paragraph(
    'src/main/java/com/learn/platform/\n'
    '├── Application.java             # Spring Boot启动类\n'
    '├── config/                       # 配置类\n'
    '│   ├── WxConfig.java             # 微信配置\n'
    '│   ├── RedisConfig.java\n'
    '│   ├── WebSocketConfig.java      # WebSocket配置\n'
    '│   └── CorsConfig.java\n'
    '├── controller/                   # 控制器层\n'
    '│   ├── UserController.java\n'
    '│   ├── CourseController.java\n'
    '│   ├── LiveController.java       # 直播控制器\n'
    '│   ├── ScheduleController.java   # 课表控制器 ⭐\n'
    '│   ├── ForumController.java\n'
    '│   ├── OrderController.java\n'
    '│   └── AdminController.java\n'
    '├── service/                      # 业务逻辑层\n'
    '│   ├── UserService.java\n'
    '│   ├── CourseService.java\n'
    '│   ├── ScheduleService.java      # 课表服务 ⭐\n'
    '│   ├── ForumService.java\n'
    '│   └── OrderService.java\n'
    '├── repository/                   # 数据访问层 (JPA)\n'
    '│   ├── UserRepository.java\n'
    '│   ├── CourseRepository.java\n'
    '│   ├── ScheduleRepository.java   # 课表Repository ⭐\n'
    '│   └── ...\n'
    '├── entity/                       # 实体类\n'
    '│   ├── User.java\n'
    '│   ├── Course.java\n'
    '│   ├── Schedule.java             # 课表实体 ⭐\n'
    '│   └── ...\n'
    '├── dto/                          # 数据传输对象\n'
    '├── common/                       # 公共类\n'
    '│   ├── Result.java               # 统一响应\n'
    '│   └── Constants.java\n'
    '├── handler/                      # WebSocket处理器\n'
    '│   └── LiveWebSocketHandler.java\n'
    '├── task/                         # 定时任务\n'
    '│   ├── ViewCountTask.java        # 浏览量同步\n'
    '│   └── ScheduleRemindTask.java   # 课表提醒任务 ⭐\n'
    '└── util/                         # 工具类\n'
    '    ├── JwtUtil.java\n'
    '    └── WxUtil.java'
)

# ==================== 保存 ====================
output_path = r'F:\26dan\基于微信小程序的在线学习平台的设计与实现\基于微信小程序的在线学习平台_技术设计文档.docx'
doc.save(output_path)
print(f'文档已生成: {output_path}')
