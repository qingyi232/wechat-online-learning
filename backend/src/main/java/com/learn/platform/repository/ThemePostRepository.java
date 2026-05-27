package com.learn.platform.repository;

import com.learn.platform.entity.ThemePost;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.data.jpa.repository.JpaRepository;
import java.util.List;

public interface ThemePostRepository extends JpaRepository<ThemePost, Integer> {
    Page<ThemePost> findByTypeOrderByViewCountDesc(Integer type, Pageable pageable);
    List<ThemePost> findByTypeOrderByViewCountDesc(Integer type);
    List<ThemePost> findByUserIdOrderByCreateTimeDesc(Integer userId);
    Page<ThemePost> findAllByOrderByCreateTimeDesc(Pageable pageable);
}
