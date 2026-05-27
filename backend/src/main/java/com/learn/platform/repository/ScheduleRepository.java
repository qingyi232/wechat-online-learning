package com.learn.platform.repository;

import com.learn.platform.entity.Schedule;
import org.springframework.data.jpa.repository.JpaRepository;
import java.util.List;

public interface ScheduleRepository extends JpaRepository<Schedule, Integer> {
    List<Schedule> findByCourseIdInAndSemesterAndStatus(List<Integer> courseIds, String semester, Integer status);
    List<Schedule> findByTeacherIdAndSemester(Integer teacherId, String semester);
    List<Schedule> findByCourseId(Integer courseId);
    List<Schedule> findBySemester(String semester);
}
