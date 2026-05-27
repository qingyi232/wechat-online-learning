package com.learn.platform.repository;

import com.learn.platform.entity.Course;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.data.jpa.repository.JpaRepository;
import java.util.List;

public interface CourseRepository extends JpaRepository<Course, Integer> {
    Page<Course> findByStatusOrderByCreateTimeDesc(Integer status, Pageable pageable);
    Page<Course> findByStatusAndCategoryIdOrderByCreateTimeDesc(Integer status, Integer categoryId, Pageable pageable);
    Page<Course> findByStatusAndNameContainingOrderByCreateTimeDesc(Integer status, String keyword, Pageable pageable);
    List<Course> findByTeacherId(Integer teacherId);
    List<Course> findByIdIn(List<Integer> ids);
    List<Course> findByCategoryId(Integer categoryId);
    long countByStatus(Integer status);
}
