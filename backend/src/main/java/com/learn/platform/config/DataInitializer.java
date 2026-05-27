package com.learn.platform.config;

import com.learn.platform.entity.*;
import com.learn.platform.repository.*;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.CommandLineRunner;
import org.springframework.stereotype.Component;

import java.util.Date;
import java.util.Calendar;

@Component
public class DataInitializer implements CommandLineRunner {

    @Autowired private UserRepository userRepository;
    @Autowired private TeacherRepository teacherRepository;
    @Autowired private CourseRepository courseRepository;
    @Autowired private CategoryRepository categoryRepository;
    @Autowired private UserOrderRepository orderRepository;
    @Autowired private CourseEvaluationRepository evaluationRepository;
    @Autowired private ThemePostRepository themePostRepository;
    @Autowired private ReplyPostRepository replyPostRepository;
    @Autowired private ScheduleRepository scheduleRepository;

    @Override
    public void run(String... args) {
        if (userRepository.count() > 0) return;

        // ===== 用户数据 =====
        User admin = createUser("admin_openid", "系统管理员", "admin", "https://images.unsplash.com/photo-1472099645785-5658abf4ff4e?w=100", 2, "admin", "admin123");
        User teacher1 = createUser("teacher1_openid", "张明远", "张明远", "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=100", 1, "teacher1", "123456");
        User teacher2 = createUser("teacher2_openid", "李思涵", "李思涵", "https://images.unsplash.com/photo-1438761681033-6461ffad8d80?w=100", 1, "teacher2", "123456");
        User teacher3 = createUser("teacher3_openid", "王建国", "王建国", "https://images.unsplash.com/photo-1500648767791-00dcc994a43e?w=100", 1, "teacher3", "123456");
        User student1 = createUser("student1_openid", "陈小明", "陈小明", "https://images.unsplash.com/photo-1535713875002-d1d0cf377fde?w=100", 0, "student1", "123456");
        User student2 = createUser("student2_openid", "刘晓丽", "刘晓丽", "https://images.unsplash.com/photo-1494790108377-be9c29b29330?w=100", 0, "student2", "123456");
        User student3 = createUser("student3_openid", "赵伟强", "赵伟强", "https://images.unsplash.com/photo-1633332755192-727a05c4013d?w=100", 0, "student3", "123456");

        // ===== 讲师数据 =====
        Teacher t1 = createTeacher(teacher1.getId(), "张明远", "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=200", "博士", "计算机科学与技术学院", "资深Java后端工程师，10年企业级开发经验，擅长Spring Boot、微服务架构设计。曾任职于阿里巴巴、字节跳动。");
        Teacher t2 = createTeacher(teacher2.getId(), "李思涵", "https://images.unsplash.com/photo-1438761681033-6461ffad8d80?w=200", "硕士", "软件工程学院", "前端技术专家，精通React、Vue.js、微信小程序开发。曾主导多个千万级用户产品的前端架构。授课风格生动有趣。");
        Teacher t3 = createTeacher(teacher3.getId(), "王建国", "https://images.unsplash.com/photo-1500648767791-00dcc994a43e?w=200", "博士", "人工智能学院", "人工智能领域专家，研究方向为深度学习与自然语言处理。发表SCI论文20余篇，主讲Python与AI课程。");

        // ===== 课程分类 =====
        Category cat1 = createCategory("编程开发", 1, "https://img.icons8.com/color/96/code.png");
        Category cat2 = createCategory("人工智能", 2, "https://img.icons8.com/color/96/artificial-intelligence.png");
        Category cat3 = createCategory("考研升学", 3, "https://img.icons8.com/color/96/graduation-cap.png");
        Category cat4 = createCategory("职业技能", 4, "https://img.icons8.com/color/96/briefcase.png");
        Category cat5 = createCategory("语言学习", 5, "https://img.icons8.com/color/96/language.png");

        // ===== 课程数据 =====
        Course c1 = createCourse("Spring Boot企业级实战", t1.getId(), cat1.getId(), 0,
                "https://images.unsplash.com/photo-1517694712202-14dd9538aa97?w=600",
                "从零开始学习Spring Boot框架，涵盖RESTful API设计、数据库操作、Redis缓存、安全认证等企业级开发核心技能。结合真实项目案例，带你掌握后端开发全流程。",
                0, null, 0, 328);
        Course c2 = createCourse("React前端工程化实践", t2.getId(), cat1.getId(), 1,
                "https://images.unsplash.com/photo-1633356122544-f134324a6cee?w=600",
                "系统学习React框架，包括组件化开发、Hooks、状态管理、路由、性能优化。结合Ant Design打造企业级后台管理系统。",
                0, 99.0f, 0, 256);
        Course c3 = createCourse("Python人工智能入门到精通", t3.getId(), cat2.getId(), 1,
                "https://images.unsplash.com/photo-1555949963-aa79dcee981c?w=600",
                "从Python基础语法到机器学习、深度学习实战。使用TensorFlow和PyTorch构建真实AI项目，包括图像识别、自然语言处理。",
                0, 199.0f, 0, 412);
        Course c4 = createCourse("微信小程序全栈开发", t2.getId(), cat1.getId(), 0,
                "https://images.unsplash.com/photo-1512941937669-90a1b58e7e9c?w=600",
                "完整学习微信小程序开发，从WXML/WXSS基础到云开发、支付功能。手把手带你开发一个完整的商城小程序项目。",
                0, null, 0, 189);
        Course c5 = createCourse("计算机考研数据结构精讲", t1.getId(), cat3.getId(), 1,
                "https://images.unsplash.com/photo-1434030216411-0b793f4b4173?w=600",
                "考研408数据结构专题精讲，覆盖线性表、树、图、排序、查找等核心考点。配合历年真题讲解，助你高效备考。",
                0, 149.0f, 0, 567);
        Course c6 = createCourse("英语四六级高效通关", t3.getId(), cat5.getId(), 0,
                "https://images.unsplash.com/photo-1546410531-bb4caa6b424d?w=600",
                "针对大学英语四六级考试，系统讲解听力、阅读、写作、翻译四大板块解题技巧。独创记忆法助你轻松过级。",
                0, null, 0, 723);

        Calendar liveStart = Calendar.getInstance();
        liveStart.add(Calendar.HOUR, 2);
        Course c7 = createCourse("Java面试通关直播课", t1.getId(), cat4.getId(), 0,
                "https://images.unsplash.com/photo-1516321318423-f06f85e504b3?w=600",
                "直播讲解Java面试高频考点，包括JVM、多线程、Spring框架、MySQL调优、Redis、分布式系统。模拟真实面试场景。",
                1, null, 1, 445);
        c7.setStartTime(liveStart.getTime());
        Calendar liveEnd = (Calendar) liveStart.clone();
        liveEnd.add(Calendar.HOUR, 2);
        c7.setEndTime(liveEnd.getTime());
        courseRepository.save(c7);

        Course c8 = createCourse("数据分析师养成计划", t3.getId(), cat4.getId(), 1,
                "https://images.unsplash.com/photo-1551288049-bebda4e38f71?w=600",
                "从Excel到Python数据分析，学习Pandas、NumPy、Matplotlib等工具。结合真实商业案例，掌握数据分析全流程。",
                0, 129.0f, 0, 198);

        // ===== 订单数据（学生已购买的课程） =====
        createOrder(student1, c1);
        createOrder(student1, c3);
        createOrder(student1, c4);
        createOrder(student1, c5);
        createOrder(student1, c7);
        createOrder(student2, c1);
        createOrder(student2, c2);
        createOrder(student2, c6);
        createOrder(student3, c3);
        createOrder(student3, c5);
        createOrder(student3, c8);

        // ===== 课程评价 =====
        createEvaluation(student1, c1, 5, "讲得非常好，Spring Boot的核心概念讲解得很清楚，项目实战环节收获很大！");
        createEvaluation(student2, c1, 4, "课程内容充实，老师讲解深入浅出。希望能多一些微服务方面的内容。");
        createEvaluation(student1, c3, 5, "Python AI课程非常棒，从基础到实战循序渐进，强烈推荐给想入门AI的同学！");
        createEvaluation(student3, c5, 5, "数据结构讲得非常透彻，真题解析很有帮助，对考研备考太有用了。");
        createEvaluation(student2, c6, 4, "英语课程很实用，四六级技巧总结得很好，记忆法确实有效。");
        createEvaluation(student3, c3, 5, "王老师讲课风趣幽默，AI入门课程设计得很合理，每节课都有收获。");

        // ===== 论坛帖子 =====
        ThemePost post1 = createPost(student1, 1, "Spring Boot项目中如何优雅地处理全局异常？",
                "最近在做毕业设计，使用Spring Boot框架。遇到异常处理的问题，想请教各位大佬，如何实现全局异常处理？@ControllerAdvice和@ExceptionHandler具体怎么用？有没有最佳实践可以分享一下？");
        ThemePost post2 = createPost(student2, 1, "React Hooks和Class组件该怎么选择？",
                "刚开始学React，发现有函数组件+Hooks和类组件两种写法，现在主流推荐哪种？Hooks有哪些常见的坑需要注意？希望有经验的同学分享一下。");
        ThemePost post3 = createPost(student3, 2, "考研数据结构——图的遍历总结",
                "总结了BFS和DFS的详细实现过程和考研常见题型，包括邻接矩阵和邻接表两种存储方式下的遍历代码。分享给正在备考的同学。");
        ThemePost post4 = createPost(teacher1, 1, "分享：微服务架构下的服务注册与发现",
                "在微服务架构中，服务注册与发现是核心组件。本文对比Eureka、Consul、Nacos三种主流方案的优缺点，结合实际项目经验给出选型建议。");

        createReply(teacher1, post1, "可以使用@ControllerAdvice注解创建全局异常处理类，配合@ExceptionHandler处理不同类型的异常。建议自定义BusinessException类，统一封装错误码和错误信息。");
        createReply(student2, post1, "补充一下，还可以实现ErrorController接口来处理404等HTTP错误。推荐看Spring Boot官方文档的Error Handling章节。");
        createReply(teacher2, post2, "现在官方推荐使用函数组件+Hooks，新项目建议直接用Hooks。注意useEffect的依赖数组要正确设置，避免无限循环。useMemo和useCallback在性能优化时很有用。");
        createReply(student1, post3, "总结得很好！补充一个考研常考点：拓扑排序也是图的重要应用，建议也整理一下。");

        // ===== 课表数据（新增功能） =====
        createSchedule(c1.getId(), t1.getId(), 1, "08:30", "10:05", "A栋教学楼301", 1, 16, 0);
        createSchedule(c1.getId(), t1.getId(), 3, "14:00", "15:35", "A栋教学楼301", 1, 16, 0);
        createSchedule(c3.getId(), t3.getId(), 2, "10:15", "11:50", "B栋实验楼202", 1, 16, 0);
        createSchedule(c3.getId(), t3.getId(), 4, "08:30", "10:05", "B栋实验楼202", 1, 16, 0);
        createSchedule(c4.getId(), t2.getId(), 1, "14:00", "15:35", "C栋机房401", 1, 16, 0);
        createSchedule(c4.getId(), t2.getId(), 5, "10:15", "11:50", "C栋机房401", 1, 8, 0);
        createSchedule(c5.getId(), t1.getId(), 2, "14:00", "15:35", "A栋教学楼501", 1, 16, 0);
        createSchedule(c5.getId(), t1.getId(), 4, "14:00", "15:35", "A栋教学楼501", 1, 16, 0);
        createSchedule(c6.getId(), t3.getId(), 3, "10:15", "11:50", "D栋语言教室102", 1, 16, 0);
        createSchedule(c6.getId(), t3.getId(), 5, "14:00", "15:35", "D栋语言教室102", 1, 16, 0);
        createSchedule(c7.getId(), t1.getId(), 6, "19:00", "21:00", "线上直播间", 1, 16, 1);
        createSchedule(c2.getId(), t2.getId(), 3, "08:30", "10:05", "C栋机房302", 1, 16, 0);
        createSchedule(c8.getId(), t3.getId(), 5, "08:30", "10:05", "B栋实验楼105", 1, 16, 0);

        System.out.println("====== 示例数据初始化完成 ======");
        System.out.println("管理员账号: admin / admin123");
        System.out.println("教师账号: teacher1 / 123456, teacher2 / 123456, teacher3 / 123456");
        System.out.println("学生账号: student1 / 123456, student2 / 123456, student3 / 123456");
    }

    private User createUser(String openid, String nickname, String name, String avatar, int role, String username, String password) {
        User u = new User();
        u.setOpenid(openid);
        u.setNickname(nickname);
        u.setName(username);
        u.setAvatar(avatar);
        u.setRole(role);
        u.setPassword(password);
        u.setCountry("中国");
        u.setProvince("湖北");
        u.setCity("武汉");
        u.setGender(role == 1 && openid.contains("teacher2") ? "女" : "男");
        u.setMobile("138" + String.format("%08d", (int)(Math.random() * 100000000)));
        return userRepository.save(u);
    }

    private Teacher createTeacher(int userId, String name, String avatar, String education, String college, String intro) {
        Teacher t = new Teacher();
        t.setUserId(userId);
        t.setName(name);
        t.setAvatar(avatar);
        t.setEducation(education);
        t.setCollege(college);
        t.setIntroduction(intro);
        t.setClickCount((int)(Math.random() * 5000) + 1000);
        t.setStudentCount((int)(Math.random() * 3000) + 500);
        return teacherRepository.save(t);
    }

    private Category createCategory(String name, int sort, String icon) {
        Category c = new Category();
        c.setName(name);
        c.setSortOrder(sort);
        c.setParentId(0);
        c.setIcon(icon);
        return categoryRepository.save(c);
    }

    private Course createCourse(String name, int teacherId, int categoryId, int hasFree, String bg, String desc, int courseType, Float price, int status, int studentCount) {
        Course c = new Course();
        c.setName(name);
        c.setTeacherId(teacherId);
        c.setCategoryId(categoryId);
        c.setHasFree(hasFree);
        c.setBackgroundPicture(bg);
        c.setDescription(desc);
        c.setCourseType(courseType);
        c.setPrice(price);
        c.setStatus(1);
        c.setViewCount((int)(Math.random() * 10000) + 500);
        c.setStudentCount(studentCount);
        c.setUrl("https://sample-videos.com/video321/mp4/720/big_buck_bunny_720p_1mb.mp4");
        return courseRepository.save(c);
    }

    private void createOrder(User student, Course course) {
        UserOrder o = new UserOrder();
        o.setUserId(student.getId());
        o.setCourseId(course.getId());
        o.setOpenid(student.getOpenid());
        o.setPayStatus(1);
        o.setPrice(course.getPrice() != null ? course.getPrice() : 0f);
        o.setMobile(student.getMobile());
        orderRepository.save(o);
    }

    private void createEvaluation(User student, Course course, int star, String content) {
        CourseEvaluation e = new CourseEvaluation();
        e.setUserId(student.getId());
        e.setCourseId(course.getId());
        e.setOpenid(student.getOpenid());
        e.setStar(star);
        e.setContent(content);
        e.setUserNickname(student.getNickname());
        e.setUserAvatar(student.getAvatar());
        evaluationRepository.save(e);
    }

    private ThemePost createPost(User user, int type, String title, String content) {
        ThemePost p = new ThemePost();
        p.setUserId(user.getId());
        p.setOpenid(user.getOpenid());
        p.setType(type);
        p.setTitle(title);
        p.setContent(content);
        p.setViewCount((int)(Math.random() * 500) + 50);
        p.setUserNickname(user.getNickname());
        p.setUserAvatar(user.getAvatar());
        return themePostRepository.save(p);
    }

    private void createReply(User user, ThemePost post, String content) {
        ReplyPost r = new ReplyPost();
        r.setUserId(user.getId());
        r.setOpenid(user.getOpenid());
        r.setThemeId(post.getId());
        r.setFatherId(0);
        r.setContent(content);
        r.setUserNickname(user.getNickname());
        r.setUserAvatar(user.getAvatar());
        replyPostRepository.save(r);
    }

    private void createSchedule(int courseId, int teacherId, int dayOfWeek, String start, String end, String location, int weekStart, int weekEnd, int scheduleType) {
        Schedule s = new Schedule();
        s.setCourseId(courseId);
        s.setTeacherId(teacherId);
        s.setDayOfWeek(dayOfWeek);
        s.setStartTime(start);
        s.setEndTime(end);
        s.setLocation(location);
        s.setWeekStart(weekStart);
        s.setWeekEnd(weekEnd);
        s.setScheduleType(scheduleType);
        s.setSemester("2026-1");
        s.setStatus(1);
        s.setRemindBefore(15);
        scheduleRepository.save(s);
    }
}
