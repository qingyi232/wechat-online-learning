-- MySQL dump 10.13  Distrib 8.0.41, for Win64 (x86_64)
--
-- Host: localhost    Database: learning_platform
-- ------------------------------------------------------
-- Server version	8.0.41

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8mb4 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `category`
--

DROP TABLE IF EXISTS `category`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `category` (
  `id` int NOT NULL AUTO_INCREMENT,
  `icon` varchar(255) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `name` varchar(50) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `parent_id` int DEFAULT NULL,
  `sort_order` int DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=6 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `category`
--

LOCK TABLES `category` WRITE;
/*!40000 ALTER TABLE `category` DISABLE KEYS */;
INSERT INTO `category` VALUES (1,'https://img.icons8.com/color/96/code.png','编程开发',0,1),(2,'https://img.icons8.com/color/96/artificial-intelligence.png','人工智能',0,2),(3,'https://img.icons8.com/color/96/graduation-cap.png','考研升学',0,3),(4,'https://img.icons8.com/color/96/briefcase.png','职业技能',0,4),(5,'https://img.icons8.com/color/96/language.png','语言学习',0,5);
/*!40000 ALTER TABLE `category` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `course`
--

DROP TABLE IF EXISTS `course`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `course` (
  `id` int NOT NULL AUTO_INCREMENT,
  `background_picture` varchar(255) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `category_id` int DEFAULT NULL,
  `course_type` int DEFAULT NULL,
  `create_time` datetime(6) DEFAULT NULL,
  `description` text COLLATE utf8mb4_unicode_ci,
  `end_time` datetime(6) DEFAULT NULL,
  `has_free` int DEFAULT NULL,
  `name` varchar(100) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `price` float DEFAULT NULL,
  `push_time` datetime(6) DEFAULT NULL,
  `room_id` int DEFAULT NULL,
  `start_time` datetime(6) DEFAULT NULL,
  `status` int DEFAULT NULL,
  `student_count` int DEFAULT NULL,
  `teacher_id` int DEFAULT NULL,
  `url` varchar(255) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `view_count` int DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=9 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `course`
--

LOCK TABLES `course` WRITE;
/*!40000 ALTER TABLE `course` DISABLE KEYS */;
INSERT INTO `course` VALUES (1,'https://images.unsplash.com/photo-1517694712202-14dd9538aa97?w=600',1,0,'2026-04-28 03:30:10.196000','从零开始学习Spring Boot框架，涵盖RESTful API设计、数据库操作、Redis缓存、安全认证等企业级开发核心技能。结合真实项目案例，带你掌握后端开发全流程。',NULL,0,'Spring Boot企业级实战',NULL,NULL,NULL,NULL,1,328,1,'https://sample-videos.com/video321/mp4/720/big_buck_bunny_720p_1mb.mp4',4662),(2,'https://images.unsplash.com/photo-1633356122544-f134324a6cee?w=600',1,0,'2026-04-28 03:30:10.208000','系统学习React框架，包括组件化开发、Hooks、状态管理、路由、性能优化。结合Ant Design打造企业级后台管理系统。',NULL,1,'React前端工程化实践',99,NULL,NULL,NULL,1,256,2,'https://sample-videos.com/video321/mp4/720/big_buck_bunny_720p_1mb.mp4',4543),(3,'https://images.unsplash.com/photo-1555949963-aa79dcee981c?w=600',2,0,'2026-04-28 03:30:10.230000','从Python基础语法到机器学习、深度学习实战。使用TensorFlow和PyTorch构建真实AI项目，包括图像识别、自然语言处理。',NULL,1,'Python人工智能入门到精通',199,NULL,NULL,NULL,1,412,3,'https://sample-videos.com/video321/mp4/720/big_buck_bunny_720p_1mb.mp4',6456),(4,'https://images.unsplash.com/photo-1512941937669-90a1b58e7e9c?w=600',1,0,'2026-04-28 03:30:10.238000','完整学习微信小程序开发，从WXML/WXSS基础到云开发、支付功能。手把手带你开发一个完整的商城小程序项目。',NULL,0,'微信小程序全栈开发',NULL,NULL,NULL,NULL,1,189,2,'https://sample-videos.com/video321/mp4/720/big_buck_bunny_720p_1mb.mp4',1978),(5,'https://images.unsplash.com/photo-1434030216411-0b793f4b4173?w=600',3,0,'2026-04-28 03:30:10.261000','考研408数据结构专题精讲，覆盖线性表、树、图、排序、查找等核心考点。配合历年真题讲解，助你高效备考。',NULL,1,'计算机考研数据结构精讲',149,NULL,NULL,NULL,1,567,1,'https://sample-videos.com/video321/mp4/720/big_buck_bunny_720p_1mb.mp4',1145),(6,'https://images.unsplash.com/photo-1546410531-bb4caa6b424d?w=600',5,0,'2026-04-28 03:30:10.268000','针对大学英语四六级考试，系统讲解听力、阅读、写作、翻译四大板块解题技巧。独创记忆法助你轻松过级。',NULL,0,'英语四六级高效通关',NULL,NULL,NULL,NULL,1,723,3,'https://sample-videos.com/video321/mp4/720/big_buck_bunny_720p_1mb.mp4',6506),(7,'https://images.unsplash.com/photo-1516321318423-f06f85e504b3?w=600',4,1,'2026-04-28 03:30:10.290000','直播讲解Java面试高频考点，包括JVM、多线程、Spring框架、MySQL调优、Redis、分布式系统。模拟真实面试场景。','2026-04-28 07:30:10.290000',0,'Java面试通关直播课',NULL,NULL,NULL,'2026-04-28 05:30:10.290000',1,445,1,'https://sample-videos.com/video321/mp4/720/big_buck_bunny_720p_1mb.mp4',4122),(8,'https://images.unsplash.com/photo-1551288049-bebda4e38f71?w=600',4,0,'2026-04-28 03:30:10.333000','从Excel到Python数据分析，学习Pandas、NumPy、Matplotlib等工具。结合真实商业案例，掌握数据分析全流程。',NULL,1,'数据分析师养成计划',129,NULL,NULL,NULL,1,199,3,'https://sample-videos.com/video321/mp4/720/big_buck_bunny_720p_1mb.mp4',5094);
/*!40000 ALTER TABLE `course` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `course_evaluation`
--

DROP TABLE IF EXISTS `course_evaluation`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `course_evaluation` (
  `id` int NOT NULL AUTO_INCREMENT,
  `content` text COLLATE utf8mb4_unicode_ci,
  `course_id` int DEFAULT NULL,
  `create_time` datetime(6) DEFAULT NULL,
  `openid` varchar(100) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `star` int DEFAULT NULL,
  `user_avatar` varchar(255) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `user_id` int DEFAULT NULL,
  `user_nickname` varchar(100) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=7 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `course_evaluation`
--

LOCK TABLES `course_evaluation` WRITE;
/*!40000 ALTER TABLE `course_evaluation` DISABLE KEYS */;
INSERT INTO `course_evaluation` VALUES (1,'讲得非常好，Spring Boot的核心概念讲解得很清楚，项目实战环节收获很大！',1,'2026-04-28 03:30:10.493000','student1_openid',5,'https://images.unsplash.com/photo-1535713875002-d1d0cf377fde?w=100',5,'陈小明'),(2,'课程内容充实，老师讲解深入浅出。希望能多一些微服务方面的内容。',1,'2026-04-28 03:30:10.519000','student2_openid',4,'https://images.unsplash.com/photo-1494790108377-be9c29b29330?w=100',6,'刘晓丽'),(3,'Python AI课程非常棒，从基础到实战循序渐进，强烈推荐给想入门AI的同学！',3,'2026-04-28 03:30:10.526000','student1_openid',5,'https://images.unsplash.com/photo-1535713875002-d1d0cf377fde?w=100',5,'陈小明'),(4,'数据结构讲得非常透彻，真题解析很有帮助，对考研备考太有用了。',5,'2026-04-28 03:30:10.553000','student3_openid',5,'https://images.unsplash.com/photo-1633332755192-727a05c4013d?w=100',7,'赵伟强'),(5,'英语课程很实用，四六级技巧总结得很好，记忆法确实有效。',6,'2026-04-28 03:30:10.559000','student2_openid',4,'https://images.unsplash.com/photo-1494790108377-be9c29b29330?w=100',6,'刘晓丽'),(6,'王老师讲课风趣幽默，AI入门课程设计得很合理，每节课都有收获。',3,'2026-04-28 03:30:10.583000','student3_openid',5,'https://images.unsplash.com/photo-1633332755192-727a05c4013d?w=100',7,'赵伟强');
/*!40000 ALTER TABLE `course_evaluation` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `reply_post`
--

DROP TABLE IF EXISTS `reply_post`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `reply_post` (
  `id` int NOT NULL AUTO_INCREMENT,
  `content` text COLLATE utf8mb4_unicode_ci,
  `create_time` datetime(6) DEFAULT NULL,
  `father_id` int DEFAULT NULL,
  `openid` varchar(100) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `theme_id` int DEFAULT NULL,
  `update_time` datetime(6) DEFAULT NULL,
  `user_avatar` varchar(255) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `user_id` int DEFAULT NULL,
  `user_nickname` varchar(100) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=5 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `reply_post`
--

LOCK TABLES `reply_post` WRITE;
/*!40000 ALTER TABLE `reply_post` DISABLE KEYS */;
INSERT INTO `reply_post` VALUES (1,'可以使用@ControllerAdvice注解创建全局异常处理类，配合@ExceptionHandler处理不同类型的异常。建议自定义BusinessException类，统一封装错误码和错误信息。','2026-04-28 03:30:10.659000',0,'teacher1_openid',1,'2026-04-28 03:30:10.659000','https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=100',2,'张明远'),(2,'补充一下，还可以实现ErrorController接口来处理404等HTTP错误。推荐看Spring Boot官方文档的Error Handling章节。','2026-04-28 03:30:10.685000',0,'student2_openid',1,'2026-04-28 03:30:10.685000','https://images.unsplash.com/photo-1494790108377-be9c29b29330?w=100',6,'刘晓丽'),(3,'现在官方推荐使用函数组件+Hooks，新项目建议直接用Hooks。注意useEffect的依赖数组要正确设置，避免无限循环。useMemo和useCallback在性能优化时很有用。','2026-04-28 03:30:10.690000',0,'teacher2_openid',2,'2026-04-28 03:30:10.690000','https://images.unsplash.com/photo-1438761681033-6461ffad8d80?w=100',3,'李思涵'),(4,'总结得很好！补充一个考研常考点：拓扑排序也是图的重要应用，建议也整理一下。','2026-04-28 03:30:10.697000',0,'student1_openid',3,'2026-04-28 03:30:10.697000','https://images.unsplash.com/photo-1535713875002-d1d0cf377fde?w=100',5,'陈小明');
/*!40000 ALTER TABLE `reply_post` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `schedule`
--

DROP TABLE IF EXISTS `schedule`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `schedule` (
  `id` int NOT NULL AUTO_INCREMENT,
  `course_id` int DEFAULT NULL,
  `create_time` datetime(6) DEFAULT NULL,
  `day_of_week` int DEFAULT NULL,
  `end_time` varchar(10) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `location` varchar(100) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `remind_before` int DEFAULT NULL,
  `schedule_type` int DEFAULT NULL,
  `semester` varchar(20) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `start_time` varchar(10) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `status` int DEFAULT NULL,
  `teacher_id` int DEFAULT NULL,
  `update_time` datetime(6) DEFAULT NULL,
  `week_end` int DEFAULT NULL,
  `week_start` int DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=14 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `schedule`
--

LOCK TABLES `schedule` WRITE;
/*!40000 ALTER TABLE `schedule` DISABLE KEYS */;
INSERT INTO `schedule` VALUES (1,1,'2026-04-28 03:30:10.720000',1,'10:05','A栋教学楼301',15,0,'2026-1','08:30',1,1,'2026-04-28 03:30:10.720000',16,1),(2,1,'2026-04-28 03:30:10.730000',3,'15:35','A栋教学楼301',15,0,'2026-1','14:00',1,1,'2026-04-28 03:30:10.730000',16,1),(3,3,'2026-04-28 03:30:10.751000',2,'11:50','B栋实验楼202',15,0,'2026-1','10:15',1,3,'2026-04-28 03:30:10.751000',16,1),(4,3,'2026-04-28 03:30:10.756000',4,'10:05','B栋实验楼202',15,0,'2026-1','08:30',1,3,'2026-04-28 03:30:10.756000',16,1),(5,4,'2026-04-28 03:30:10.765000',1,'15:35','C栋机房401',15,0,'2026-1','14:00',1,2,'2026-04-28 03:30:10.765000',16,1),(6,4,'2026-04-28 03:30:10.786000',5,'11:50','C栋机房401',15,0,'2026-1','10:15',1,2,'2026-04-28 03:30:10.786000',8,1),(7,5,'2026-04-28 03:30:10.791000',2,'15:35','A栋教学楼501',15,0,'2026-1','14:00',1,1,'2026-04-28 03:30:10.791000',16,1),(8,5,'2026-04-28 03:30:10.799000',4,'15:35','A栋教学楼501',15,0,'2026-1','14:00',1,1,'2026-04-28 03:30:10.799000',16,1),(9,6,'2026-04-28 03:30:10.819000',3,'11:50','D栋语言教室102',15,0,'2026-1','10:15',1,3,'2026-04-28 03:30:10.819000',16,1),(10,6,'2026-04-28 03:30:10.825000',5,'15:35','D栋语言教室102',15,0,'2026-1','14:00',1,3,'2026-04-28 03:30:10.825000',16,1),(11,7,'2026-04-28 03:30:10.832000',6,'21:00','线上直播间',15,1,'2026-1','19:00',1,1,'2026-04-28 03:30:10.832000',16,1),(12,2,'2026-04-28 03:30:10.852000',3,'10:05','C栋机房302',15,0,'2026-1','08:30',1,2,'2026-04-28 03:30:10.852000',16,1),(13,8,'2026-04-28 03:30:10.859000',5,'10:05','B栋实验楼105',15,0,'2026-1','08:30',1,3,'2026-04-28 03:30:10.859000',16,1);
/*!40000 ALTER TABLE `schedule` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `teacher`
--

DROP TABLE IF EXISTS `teacher`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `teacher` (
  `id` int NOT NULL AUTO_INCREMENT,
  `avatar` varchar(255) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `click_count` int DEFAULT NULL,
  `college` varchar(100) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `education` varchar(100) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `introduction` text COLLATE utf8mb4_unicode_ci,
  `name` varchar(100) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `student_count` int DEFAULT NULL,
  `user_id` int DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `teacher`
--

LOCK TABLES `teacher` WRITE;
/*!40000 ALTER TABLE `teacher` DISABLE KEYS */;
INSERT INTO `teacher` VALUES (1,'https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=200',1457,'计算机科学与技术学院','博士','资深Java后端工程师，10年企业级开发经验，擅长Spring Boot、微服务架构设计。曾任职于阿里巴巴、字节跳动。','张明远',2426,2),(2,'https://images.unsplash.com/photo-1438761681033-6461ffad8d80?w=200',2916,'软件工程学院','硕士','前端技术专家，精通React、Vue.js、微信小程序开发。曾主导多个千万级用户产品的前端架构。授课风格生动有趣。','李思涵',1209,3),(3,'https://images.unsplash.com/photo-1500648767791-00dcc994a43e?w=200',1771,'人工智能学院','博士','人工智能领域专家，研究方向为深度学习与自然语言处理。发表SCI论文20余篇，主讲Python与AI课程。','王建国',2093,4);
/*!40000 ALTER TABLE `teacher` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `theme_post`
--

DROP TABLE IF EXISTS `theme_post`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `theme_post` (
  `id` int NOT NULL AUTO_INCREMENT,
  `content` text COLLATE utf8mb4_unicode_ci,
  `create_time` datetime(6) DEFAULT NULL,
  `openid` varchar(100) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `title` varchar(100) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `type` int DEFAULT NULL,
  `update_time` datetime(6) DEFAULT NULL,
  `user_avatar` varchar(255) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `user_id` int DEFAULT NULL,
  `user_nickname` varchar(100) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `view_count` int DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=7 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `theme_post`
--

LOCK TABLES `theme_post` WRITE;
/*!40000 ALTER TABLE `theme_post` DISABLE KEYS */;
INSERT INTO `theme_post` VALUES (1,'最近在做毕业设计，使用Spring Boot框架。遇到异常处理的问题，想请教各位大佬，如何实现全局异常处理？@ControllerAdvice和@ExceptionHandler具体怎么用？有没有最佳实践可以分享一下？','2026-04-28 03:30:10.593000','student1_openid','Spring Boot项目中如何优雅地处理全局异常？',1,'2026-04-28 03:30:10.593000','https://images.unsplash.com/photo-1535713875002-d1d0cf377fde?w=100',5,'陈小明',175),(2,'刚开始学React，发现有函数组件+Hooks和类组件两种写法，现在主流推荐哪种？Hooks有哪些常见的坑需要注意？希望有经验的同学分享一下。','2026-04-28 03:30:10.617000','student2_openid','React Hooks和Class组件该怎么选择？',1,'2026-04-28 03:30:10.617000','https://images.unsplash.com/photo-1494790108377-be9c29b29330?w=100',6,'刘晓丽',348),(3,'总结了BFS和DFS的详细实现过程和考研常见题型，包括邻接矩阵和邻接表两种存储方式下的遍历代码。分享给正在备考的同学。','2026-04-28 03:30:10.625000','student3_openid','考研数据结构——图的遍历总结',2,'2026-04-28 03:30:10.625000','https://images.unsplash.com/photo-1633332755192-727a05c4013d?w=100',7,'赵伟强',400),(4,'在微服务架构中，服务注册与发现是核心组件。本文对比Eureka、Consul、Nacos三种主流方案的优缺点，结合实际项目经验给出选型建议。','2026-04-28 03:30:10.649000','teacher1_openid','分享：微服务架构下的服务注册与发现',1,'2026-04-28 03:30:10.649000','https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=100',2,'张明远',523),(5,'1','2026-04-28 03:31:23.487000','student1_openid','1',1,'2026-04-28 03:31:23.487000','https://images.unsplash.com/photo-1535713875002-d1d0cf377fde?w=100',5,'陈小明',0),(6,'2','2026-04-28 04:09:27.396000','student1_openid','2',1,'2026-04-28 04:09:27.396000','https://images.unsplash.com/photo-1535713875002-d1d0cf377fde?w=100',5,'陈小明',0);
/*!40000 ALTER TABLE `theme_post` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `user`
--

DROP TABLE IF EXISTS `user`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `user` (
  `id` int NOT NULL AUTO_INCREMENT,
  `avatar` varchar(255) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `city` varchar(20) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `country` varchar(20) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `create_time` datetime(6) DEFAULT NULL,
  `gender` varchar(10) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `mobile` varchar(100) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `name` varchar(100) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `nickname` varchar(100) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `openid` varchar(100) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `password` varchar(100) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `province` varchar(20) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `role` int DEFAULT NULL,
  `update_time` datetime(6) DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `UK_bpouh13r5970grppm1u0a5lu` (`openid`)
) ENGINE=InnoDB AUTO_INCREMENT=8 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `user`
--

LOCK TABLES `user` WRITE;
/*!40000 ALTER TABLE `user` DISABLE KEYS */;
INSERT INTO `user` VALUES (1,'https://images.unsplash.com/photo-1472099645785-5658abf4ff4e?w=100','武汉','中国','2026-04-28 03:30:09.954000','男','13811122288','admin','系统管理员','admin_openid','admin123','湖北',2,'2026-04-28 03:30:09.954000'),(2,'https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=100','武汉','中国','2026-04-28 03:30:10.004000','男','13830645924','teacher1','张明远','teacher1_openid','123456','湖北',1,'2026-04-28 03:30:10.004000'),(3,'https://images.unsplash.com/photo-1438761681033-6461ffad8d80?w=100','武汉','中国','2026-04-28 03:30:10.014000','女','13844613665','teacher2','李思涵','teacher2_openid','123456','湖北',1,'2026-04-28 03:30:10.014000'),(4,'https://images.unsplash.com/photo-1500648767791-00dcc994a43e?w=100','武汉','中国','2026-04-28 03:30:10.036000','男','13849727439','teacher3','王建国','teacher3_openid','123456','湖北',1,'2026-04-28 03:30:10.036000'),(5,'https://images.unsplash.com/photo-1535713875002-d1d0cf377fde?w=100','武汉','中国','2026-04-28 03:30:10.043000','男','13812217051','student1','陈小明','student1_openid','123456','湖北',0,'2026-04-28 03:30:10.043000'),(6,'https://images.unsplash.com/photo-1494790108377-be9c29b29330?w=100','武汉','中国','2026-04-28 03:30:10.066000','男','13871595281','student2','刘晓丽','student2_openid','123456','湖北',0,'2026-04-28 03:30:10.066000'),(7,'https://images.unsplash.com/photo-1633332755192-727a05c4013d?w=100','武汉','中国','2026-04-28 03:30:10.073000','男','13854482993','student3','赵伟强','student3_openid','123456','湖北',0,'2026-04-28 03:30:10.073000');
/*!40000 ALTER TABLE `user` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `user_order`
--

DROP TABLE IF EXISTS `user_order`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `user_order` (
  `id` int NOT NULL AUTO_INCREMENT,
  `course_id` int DEFAULT NULL,
  `create_time` datetime(6) DEFAULT NULL,
  `mobile` varchar(100) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `openid` varchar(100) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `pay_status` int DEFAULT NULL,
  `price` float DEFAULT NULL,
  `user_id` int DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=13 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `user_order`
--

LOCK TABLES `user_order` WRITE;
/*!40000 ALTER TABLE `user_order` DISABLE KEYS */;
INSERT INTO `user_order` VALUES (1,1,'2026-04-28 03:30:10.359000','13812217051','student1_openid',1,0,5),(2,3,'2026-04-28 03:30:10.367000','13812217051','student1_openid',1,199,5),(3,4,'2026-04-28 03:30:10.388000','13812217051','student1_openid',1,0,5),(4,5,'2026-04-28 03:30:10.392000','13812217051','student1_openid',1,149,5),(5,7,'2026-04-28 03:30:10.400000','13812217051','student1_openid',1,0,5),(6,1,'2026-04-28 03:30:10.419000','13871595281','student2_openid',1,0,6),(7,2,'2026-04-28 03:30:10.424000','13871595281','student2_openid',1,99,6),(8,6,'2026-04-28 03:30:10.432000','13871595281','student2_openid',1,0,6),(9,3,'2026-04-28 03:30:10.452000','13854482993','student3_openid',1,199,7),(10,5,'2026-04-28 03:30:10.462000','13854482993','student3_openid',1,149,7),(11,8,'2026-04-28 03:30:10.483000','13854482993','student3_openid',1,129,7),(12,8,'2026-04-28 04:09:00.864000','','student1_openid',1,129,5);
/*!40000 ALTER TABLE `user_order` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-05-21  2:35:22
