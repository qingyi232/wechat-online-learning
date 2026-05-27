package com.learn.platform.repository;

import com.learn.platform.entity.User;
import org.springframework.data.jpa.repository.JpaRepository;
import java.util.List;
import java.util.Optional;

public interface UserRepository extends JpaRepository<User, Integer> {
    Optional<User> findByOpenid(String openid);
    Optional<User> findByNameAndPassword(String name, String password);
    List<User> findByRole(Integer role);
    List<User> findByNicknameContaining(String keyword);
}
