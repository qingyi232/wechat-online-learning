package com.learn.platform.controller;

import com.learn.platform.common.Result;
import com.learn.platform.entity.Course;
import com.learn.platform.entity.Schedule;
import com.learn.platform.repository.*;
import com.learn.platform.util.JwtUtil;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.*;

import java.util.*;
import java.util.stream.Collectors;

@RestController
@RequestMapping("/api/schedule")
public class ScheduleController {

    @Autowired private ScheduleRepository scheduleRepository;
    @Autowired private UserOrderRepository orderRepository;
    @Autowired private CourseRepository courseRepository;
    @Autowired private TeacherRepository teacherRepository;
    @Autowired private JwtUtil jwtUtil;

    @GetMapping("/my")
    public Result<?> mySchedule(
            @RequestHeader(value = "Authorization", required = false) String token,
            @RequestParam(defaultValue = "2026-1") String semester) {
        try {
            Integer userId = jwtUtil.getUserId(token.replace("Bearer ", ""));
            List<Integer> courseIds = orderRepository.findPaidCourseIdsByUserId(userId);
            if (courseIds.isEmpty()) return Result.success(Collections.emptyList());

            List<Schedule> schedules = scheduleRepository.findByCourseIdInAndSemesterAndStatus(courseIds, semester, 1);
            return Result.success(buildScheduleData(schedules));
        } catch (Exception e) {
            return Result.error(401, "请先登录");
        }
    }

    @GetMapping("/week")
    public Result<?> weekSchedule(
            @RequestHeader(value = "Authorization", required = false) String token,
            @RequestParam int weekNum,
            @RequestParam(defaultValue = "2026-1") String semester) {
        try {
            Integer userId = jwtUtil.getUserId(token.replace("Bearer ", ""));
            List<Integer> courseIds = orderRepository.findPaidCourseIdsByUserId(userId);
            if (courseIds.isEmpty()) return Result.success(Collections.emptyList());

            List<Schedule> schedules = scheduleRepository.findByCourseIdInAndSemesterAndStatus(courseIds, semester, 1);
            List<Map<String, Object>> filtered = schedules.stream()
                    .filter(s -> weekNum >= s.getWeekStart() && weekNum <= s.getWeekEnd())
                    .filter(s -> {
                        if (s.getScheduleType() == 0) return true;
                        if (s.getScheduleType() == 1) return weekNum % 2 == 1;
                        return weekNum % 2 == 0;
                    })
                    .map(this::toScheduleMap)
                    .collect(Collectors.toList());

            return Result.success(filtered);
        } catch (Exception e) {
            return Result.error(401, "请先登录");
        }
    }

    @GetMapping("/today")
    public Result<?> todaySchedule(@RequestHeader(value = "Authorization", required = false) String token) {
        try {
            Integer userId = jwtUtil.getUserId(token.replace("Bearer ", ""));
            List<Integer> courseIds = orderRepository.findPaidCourseIdsByUserId(userId);
            if (courseIds.isEmpty()) return Result.success(Collections.emptyList());

            Calendar cal = Calendar.getInstance();
            int dayOfWeek = cal.get(Calendar.DAY_OF_WEEK);
            int mappedDay = dayOfWeek == 1 ? 7 : dayOfWeek - 1;

            List<Schedule> schedules = scheduleRepository.findByCourseIdInAndSemesterAndStatus(courseIds, "2026-1", 1);
            List<Map<String, Object>> today = schedules.stream()
                    .filter(s -> s.getDayOfWeek() == mappedDay)
                    .map(this::toScheduleMap)
                    .sorted(Comparator.comparing(m -> (String) m.get("startTime")))
                    .collect(Collectors.toList());

            return Result.success(today);
        } catch (Exception e) {
            return Result.error(401, "请先登录");
        }
    }

    @PostMapping("/create")
    public Result<?> create(@RequestBody Schedule schedule) {
        scheduleRepository.save(schedule);
        return Result.success(schedule);
    }

    @PutMapping("/update/{id}")
    public Result<?> update(@PathVariable Integer id, @RequestBody Schedule params) {
        return scheduleRepository.findById(id).map(s -> {
            if (params.getDayOfWeek() != null) s.setDayOfWeek(params.getDayOfWeek());
            if (params.getStartTime() != null) s.setStartTime(params.getStartTime());
            if (params.getEndTime() != null) s.setEndTime(params.getEndTime());
            if (params.getLocation() != null) s.setLocation(params.getLocation());
            if (params.getWeekStart() != null) s.setWeekStart(params.getWeekStart());
            if (params.getWeekEnd() != null) s.setWeekEnd(params.getWeekEnd());
            if (params.getScheduleType() != null) s.setScheduleType(params.getScheduleType());
            if (params.getStatus() != null) s.setStatus(params.getStatus());
            s.setUpdateTime(new Date());
            scheduleRepository.save(s);
            return Result.success(s);
        }).orElse(Result.error("课表记录不存在"));
    }

    @DeleteMapping("/delete/{id}")
    public Result<?> delete(@PathVariable Integer id) {
        scheduleRepository.deleteById(id);
        return Result.success();
    }

    @GetMapping("/conflicts")
    public Result<?> checkConflicts(
            @RequestHeader("Authorization") String token,
            @RequestParam Integer courseId) {
        try {
            Integer userId = jwtUtil.getUserId(token.replace("Bearer ", ""));
            List<Integer> courseIds = orderRepository.findPaidCourseIdsByUserId(userId);
            List<Schedule> mySchedules = scheduleRepository.findByCourseIdInAndSemesterAndStatus(courseIds, "2026-1", 1);
            List<Schedule> newSchedules = scheduleRepository.findByCourseId(courseId);

            List<Map<String, Object>> conflicts = new ArrayList<>();
            for (Schedule ns : newSchedules) {
                for (Schedule ms : mySchedules) {
                    if (ns.getDayOfWeek().equals(ms.getDayOfWeek()) && hasTimeOverlap(ns, ms)) {
                        Map<String, Object> conflict = new HashMap<>();
                        conflict.put("existingSchedule", toScheduleMap(ms));
                        conflict.put("newSchedule", toScheduleMap(ns));
                        conflicts.add(conflict);
                    }
                }
            }
            return Result.success(conflicts);
        } catch (Exception e) {
            return Result.error(401, "请先登录");
        }
    }

    private boolean hasTimeOverlap(Schedule a, Schedule b) {
        return a.getStartTime().compareTo(b.getEndTime()) < 0
                && a.getEndTime().compareTo(b.getStartTime()) > 0;
    }

    private List<Map<String, Object>> buildScheduleData(List<Schedule> schedules) {
        return schedules.stream().map(this::toScheduleMap).collect(Collectors.toList());
    }

    private Map<String, Object> toScheduleMap(Schedule s) {
        Map<String, Object> m = new HashMap<>();
        m.put("id", s.getId());
        m.put("courseId", s.getCourseId());
        m.put("dayOfWeek", s.getDayOfWeek());
        m.put("startTime", s.getStartTime());
        m.put("endTime", s.getEndTime());
        m.put("location", s.getLocation());
        m.put("weekStart", s.getWeekStart());
        m.put("weekEnd", s.getWeekEnd());
        m.put("scheduleType", s.getScheduleType());
        m.put("semester", s.getSemester());

        courseRepository.findById(s.getCourseId()).ifPresent(c -> {
            m.put("courseName", c.getName());
            m.put("courseType", c.getCourseType());
            m.put("backgroundPicture", c.getBackgroundPicture());
        });
        teacherRepository.findById(s.getTeacherId()).ifPresent(t -> m.put("teacherName", t.getName()));
        return m;
    }
}
