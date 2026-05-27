package com.learn.platform.repository;

import com.learn.platform.entity.ReplyPost;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.data.jpa.repository.JpaRepository;

public interface ReplyPostRepository extends JpaRepository<ReplyPost, Integer> {
    Page<ReplyPost> findByThemeIdOrderByCreateTimeDesc(Integer themeId, Pageable pageable);
    void deleteByThemeId(Integer themeId);
    long countByThemeId(Integer themeId);
}
