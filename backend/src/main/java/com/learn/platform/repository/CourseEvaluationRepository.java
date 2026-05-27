package com.learn.platform.repository;

import com.learn.platform.entity.CourseEvaluation;
import org.springframework.data.jpa.repository.JpaRepository;
import java.util.List;

public interface CourseEvaluationRepository extends JpaRepository<CourseEvaluation, Integer> {
    List<CourseEvaluation> findByCourseIdOrderByCreateTimeDesc(Integer courseId);
}
