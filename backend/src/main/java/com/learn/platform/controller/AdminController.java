package com.learn.platform.controller;

import com.learn.platform.common.Result;
import com.learn.platform.entity.*;
import com.learn.platform.repository.*;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.data.domain.PageRequest;
import org.springframework.web.bind.annotation.*;

import java.util.*;
import java.util.stream.Collectors;

@RestController
@RequestMapping("/api/admin")
public class AdminController {

    @Autowired private UserRepository userRepository;
    @Autowired private CourseRepository courseRepository;
    @Autowired private CategoryRepository categoryRepository;
    @Autowired private TeacherRepository teacherRepository;
    @Autowired private ThemePostRepository themePostRepository;
    @Autowired private UserOrderRepository orderRepository;
    @Autowired private ScheduleRepository scheduleRepository;

    @GetMapping("/dashboard")
    public Result<?> dashboard() {
        Map<String, Object> stats = new HashMap<>();
        stats.put("userCount", userRepository.count());
        stats.put("courseCount", courseRepository.count());
        stats.put("orderCount", orderRepository.count());
        stats.put("postCount", themePostRepository.count());
        stats.put("teacherCount", teacherRepository.count());
        stats.put("onlineCourseCount", courseRepository.countByStatus(1));
        return Result.success(stats);
    }

    @GetMapping("/users")
    public Result<?> listUsers(@RequestParam(required = false) Integer role) {
        if (role != null) {
            return Result.success(userRepository.findByRole(role));
        }
        return Result.success(userRepository.findAll());
    }

    @PutMapping("/user/{id}/role")
    public Result<?> updateUserRole(@PathVariable Integer id, @RequestBody Map<String, Integer> params) {
        return userRepository.findById(id).map(user -> {
            user.setRole(params.get("role"));
            userRepository.save(user);
            return Result.success(user);
        }).orElse(Result.error("用户不存在"));
    }

    @DeleteMapping("/user/{id}")
    public Result<?> deleteUser(@PathVariable Integer id) {
        userRepository.deleteById(id);
        return Result.success();
    }

    @GetMapping("/courses")
    public Result<?> listCourses(@RequestParam(defaultValue = "0") int page, @RequestParam(defaultValue = "20") int size) {
        return Result.success(courseRepository.findAll(PageRequest.of(page, size)));
    }

    @PostMapping("/course")
    public Result<?> createCourse(@RequestBody Course course) {
        courseRepository.save(course);
        return Result.success(course);
    }

    @PutMapping("/course/{id}")
    public Result<?> updateCourse(@PathVariable Integer id, @RequestBody Course params) {
        return courseRepository.findById(id).map(c -> {
            if (params.getName() != null) c.setName(params.getName());
            if (params.getDescription() != null) c.setDescription(params.getDescription());
            if (params.getBackgroundPicture() != null) c.setBackgroundPicture(params.getBackgroundPicture());
            if (params.getStatus() != null) c.setStatus(params.getStatus());
            if (params.getHasFree() != null) c.setHasFree(params.getHasFree());
            if (params.getPrice() != null) c.setPrice(params.getPrice());
            if (params.getCategoryId() != null) c.setCategoryId(params.getCategoryId());
            if (params.getCourseType() != null) c.setCourseType(params.getCourseType());
            if (params.getUrl() != null) c.setUrl(params.getUrl());
            courseRepository.save(c);
            return Result.success(c);
        }).orElse(Result.error("课程不存在"));
    }

    @DeleteMapping("/course/{id}")
    public Result<?> deleteCourse(@PathVariable Integer id) {
        courseRepository.deleteById(id);
        return Result.success();
    }

    @GetMapping("/categories")
    public Result<?> listCategories() {
        return Result.success(categoryRepository.findAll());
    }

    @PostMapping("/category")
    public Result<?> createCategory(@RequestBody Category category) {
        categoryRepository.save(category);
        return Result.success(category);
    }

    @PutMapping("/category/{id}")
    public Result<?> updateCategory(@PathVariable Integer id, @RequestBody Category params) {
        return categoryRepository.findById(id).map(c -> {
            if (params.getName() != null) c.setName(params.getName());
            if (params.getSortOrder() != null) c.setSortOrder(params.getSortOrder());
            categoryRepository.save(c);
            return Result.success(c);
        }).orElse(Result.error("分类不存在"));
    }

    @DeleteMapping("/category/{id}")
    public Result<?> deleteCategory(@PathVariable Integer id) {
        categoryRepository.deleteById(id);
        return Result.success();
    }

    @GetMapping("/teachers")
    public Result<?> listTeachers() {
        return Result.success(teacherRepository.findAll());
    }

    @GetMapping("/orders")
    public Result<?> listOrders() {
        List<UserOrder> orders = orderRepository.findAll();
        List<Map<String, Object>> result = new ArrayList<>();
        for (UserOrder o : orders) {
            Map<String, Object> m = new HashMap<>();
            m.put("id", o.getId());
            m.put("userId", o.getUserId());
            m.put("courseId", o.getCourseId());
            m.put("payStatus", o.getPayStatus());
            m.put("price", o.getPrice());
            m.put("createTime", o.getCreateTime());
            m.put("mobile", o.getMobile());
            courseRepository.findById(o.getCourseId()).ifPresent(c -> m.put("courseName", c.getName()));
            userRepository.findById(o.getUserId()).ifPresent(u -> m.put("userName", u.getNickname()));
            result.add(m);
        }
        return Result.success(result);
    }

    @GetMapping("/schedules")
    public Result<?> listSchedules(@RequestParam(defaultValue = "2026-1") String semester) {
        List<Schedule> schedules = scheduleRepository.findBySemester(semester);
        List<Map<String, Object>> result = new ArrayList<>();
        for (Schedule s : schedules) {
            Map<String, Object> m = new HashMap<>();
            m.put("id", s.getId());
            m.put("courseId", s.getCourseId());
            m.put("teacherId", s.getTeacherId());
            m.put("dayOfWeek", s.getDayOfWeek());
            m.put("startTime", s.getStartTime());
            m.put("endTime", s.getEndTime());
            m.put("location", s.getLocation());
            m.put("weekStart", s.getWeekStart());
            m.put("weekEnd", s.getWeekEnd());
            m.put("scheduleType", s.getScheduleType());
            m.put("semester", s.getSemester());
            m.put("status", s.getStatus());
            courseRepository.findById(s.getCourseId()).ifPresent(c -> m.put("courseName", c.getName()));
            teacherRepository.findById(s.getTeacherId()).ifPresent(t -> m.put("teacherName", t.getName()));
            result.add(m);
        }
        return Result.success(result);
    }
}
