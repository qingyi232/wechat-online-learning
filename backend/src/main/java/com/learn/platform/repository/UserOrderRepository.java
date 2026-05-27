package com.learn.platform.repository;

import com.learn.platform.entity.UserOrder;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import java.util.List;
import java.util.Optional;

public interface UserOrderRepository extends JpaRepository<UserOrder, Integer> {
    List<UserOrder> findByUserIdAndPayStatus(Integer userId, Integer payStatus);
    List<UserOrder> findByUserId(Integer userId);
    Optional<UserOrder> findByUserIdAndCourseId(Integer userId, Integer courseId);

    @Query("SELECT o.courseId FROM UserOrder o WHERE o.userId = ?1 AND o.payStatus = 1")
    List<Integer> findPaidCourseIdsByUserId(Integer userId);
}
