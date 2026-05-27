package com.learn.platform.controller;

import com.learn.platform.common.Result;
import com.learn.platform.entity.*;
import com.learn.platform.repository.*;
import com.learn.platform.util.JwtUtil;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.PageRequest;
import org.springframework.web.bind.annotation.*;

import java.util.*;
import java.util.stream.Collectors;

@RestController
@RequestMapping("/api/course")
public class CourseController {

    @Autowired private CourseRepository courseRepository;
    @Autowired private CategoryRepository categoryRepository;
    @Autowired private TeacherRepository teacherRepository;
    @Autowired private UserOrderRepository orderRepository;
    @Autowired private CourseEvaluationRepository evaluationRepository;
    @Autowired private JwtUtil jwtUtil;

    @GetMapping("/list")
    public Result<?> list(
            @RequestParam(defaultValue = "0") int page,
            @RequestParam(defaultValue = "10") int size,
            @RequestParam(required = false) Integer categoryId,
            @RequestParam(required = false) String keyword) {

        Page<Course> coursePage;
        if (keyword != null && !keyword.isEmpty()) {
            coursePage = courseRepository.findByStatusAndNameContainingOrderByCreateTimeDesc(1, keyword, PageRequest.of(page, size));
        } else if (categoryId != null) {
            coursePage = courseRepository.findByStatusAndCategoryIdOrderByCreateTimeDesc(1, categoryId, PageRequest.of(page, size));
        } else {
            coursePage = courseRepository.findByStatusOrderByCreateTimeDesc(1, PageRequest.of(page, size));
        }

        List<Map<String, Object>> list = coursePage.getContent().stream().map(c -> {
            Map<String, Object> m = new HashMap<>();
            m.put("id", c.getId());
            m.put("name", c.getName());
            m.put("backgroundPicture", c.getBackgroundPicture());
            m.put("description", c.getDescription());
            m.put("hasFree", c.getHasFree());
            m.put("price", c.getPrice());
            m.put("courseType", c.getCourseType());
            m.put("viewCount", c.getViewCount());
            m.put("studentCount", c.getStudentCount());
            m.put("startTime", c.getStartTime());
            m.put("createTime", c.getCreateTime());
            teacherRepository.findById(c.getTeacherId()).ifPresent(t -> {
                m.put("teacherName", t.getName());
                m.put("teacherAvatar", t.getAvatar());
            });
            return m;
        }).collect(Collectors.toList());

        Map<String, Object> result = new HashMap<>();
        result.put("content", list);
        result.put("totalPages", coursePage.getTotalPages());
        result.put("totalElements", coursePage.getTotalElements());
        result.put("currentPage", page);
        return Result.success(result);
    }

    @GetMapping("/{id}")
    public Result<?> detail(@PathVariable Integer id) {
        return courseRepository.findById(id).map(course -> {
            Map<String, Object> data = new HashMap<>();
            data.put("course", course);
            teacherRepository.findById(course.getTeacherId()).ifPresent(t -> data.put("teacher", t));
            List<CourseEvaluation> evals = evaluationRepository.findByCourseIdOrderByCreateTimeDesc(course.getId());
            data.put("evaluations", evals);

            course.setViewCount(course.getViewCount() + 1);
            courseRepository.save(course);
            return Result.success(data);
        }).orElse(Result.error("课程不存在"));
    }

    @GetMapping("/category")
    public Result<?> categories() {
        return Result.success(categoryRepository.findByParentIdOrderBySortOrder(0));
    }

    @GetMapping("/my")
    public Result<?> myCourses(@RequestHeader(value = "Authorization", required = false) String token) {
        try {
            Integer userId = jwtUtil.getUserId(token.replace("Bearer ", ""));
            List<Integer> courseIds = orderRepository.findPaidCourseIdsByUserId(userId);
            if (courseIds.isEmpty()) return Result.success(Collections.emptyList());

            List<Course> courses = courseRepository.findByIdIn(courseIds);
            List<Map<String, Object>> list = courses.stream().map(c -> {
                Map<String, Object> m = new HashMap<>();
                m.put("id", c.getId());
                m.put("name", c.getName());
                m.put("backgroundPicture", c.getBackgroundPicture());
                m.put("courseType", c.getCourseType());
                teacherRepository.findById(c.getTeacherId()).ifPresent(t -> m.put("teacherName", t.getName()));
                return m;
            }).collect(Collectors.toList());
            return Result.success(list);
        } catch (Exception e) {
            return Result.error(401, "请先登录");
        }
    }

    @PostMapping("/enroll/{id}")
    public Result<?> enroll(@PathVariable Integer id, @RequestHeader("Authorization") String token) {
        try {
            Integer userId = jwtUtil.getUserId(token.replace("Bearer ", ""));
            String openid = jwtUtil.getOpenid(token.replace("Bearer ", ""));

            Optional<UserOrder> existing = orderRepository.findByUserIdAndCourseId(userId, id);
            if (existing.isPresent() && existing.get().getPayStatus() == 1) {
                return Result.error("您已购买该课程");
            }

            Course course = courseRepository.findById(id).orElse(null);
            if (course == null) return Result.error("课程不存在");

            UserOrder order = existing.orElseGet(UserOrder::new);
            order.setUserId(userId);
            order.setCourseId(id);
            order.setOpenid(openid);
            order.setPrice(course.getPrice() != null ? course.getPrice() : 0f);
            order.setPayStatus(1);
            order.setMobile("");
            orderRepository.save(order);

            course.setStudentCount(course.getStudentCount() + 1);
            courseRepository.save(course);
            return Result.success(order);
        } catch (Exception e) {
            return Result.error(401, "请先登录");
        }
    }

    @PostMapping("/evaluate")
    public Result<?> evaluate(@RequestHeader("Authorization") String token, @RequestBody CourseEvaluation eval) {
        try {
            Integer userId = jwtUtil.getUserId(token.replace("Bearer ", ""));
            eval.setUserId(userId);
            eval.setOpenid(jwtUtil.getOpenid(token.replace("Bearer ", "")));
            evaluationRepository.save(eval);
            return Result.success(eval);
        } catch (Exception e) {
            return Result.error(401, "请先登录");
        }
    }
}
