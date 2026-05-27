package com.learn.platform.controller;

import com.learn.platform.common.Result;
import com.learn.platform.entity.User;
import com.learn.platform.repository.UserRepository;
import com.learn.platform.util.JwtUtil;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.*;

import java.util.HashMap;
import java.util.Map;
import java.util.Optional;

@RestController
@RequestMapping("/api/user")
public class UserController {

    @Autowired
    private UserRepository userRepository;
    @Autowired
    private JwtUtil jwtUtil;

    @PostMapping("/wxLogin")
    public Result<?> wxLogin(@RequestBody Map<String, String> params) {
        String openid = params.get("openid");
        String nickname = params.get("nickname");
        String avatar = params.get("avatar");

        if (openid == null || openid.isEmpty()) {
            return Result.error("openid不能为空");
        }

        User user = userRepository.findByOpenid(openid).orElseGet(() -> {
            User u = new User();
            u.setOpenid(openid);
            u.setNickname(nickname != null ? nickname : "微信用户");
            u.setAvatar(avatar != null ? avatar : "");
            u.setRole(0);
            u.setName(nickname != null ? nickname : "微信用户");
            u.setCountry("中国");
            u.setProvince("");
            u.setCity("");
            u.setGender("未知");
            u.setMobile("");
            return userRepository.save(u);
        });

        String token = jwtUtil.generateToken(user.getId(), user.getRole(), user.getOpenid());
        Map<String, Object> data = new HashMap<>();
        data.put("token", token);
        data.put("userInfo", user);
        return Result.success(data);
    }

    @PostMapping("/login")
    public Result<?> login(@RequestBody Map<String, String> params) {
        String name = params.get("name");
        String password = params.get("password");

        Optional<User> opt = userRepository.findByNameAndPassword(name, password);
        if (opt.isEmpty()) {
            return Result.error(401, "用户名或密码错误");
        }
        User user = opt.get();
        String token = jwtUtil.generateToken(user.getId(), user.getRole(), user.getOpenid());
        Map<String, Object> data = new HashMap<>();
        data.put("token", token);
        data.put("userInfo", user);
        return Result.success(data);
    }

    @GetMapping("/info")
    public Result<?> getUserInfo(@RequestHeader("Authorization") String token) {
        try {
            Integer userId = jwtUtil.getUserId(token.replace("Bearer ", ""));
            return userRepository.findById(userId)
                    .map(Result::success)
                    .orElse(Result.error("用户不存在"));
        } catch (Exception e) {
            return Result.error(401, "token无效");
        }
    }

    @PutMapping("/update")
    public Result<?> updateUser(@RequestHeader("Authorization") String token, @RequestBody User params) {
        try {
            Integer userId = jwtUtil.getUserId(token.replace("Bearer ", ""));
            return userRepository.findById(userId).map(user -> {
                if (params.getNickname() != null) user.setNickname(params.getNickname());
                if (params.getAvatar() != null) user.setAvatar(params.getAvatar());
                if (params.getMobile() != null) user.setMobile(params.getMobile());
                if (params.getGender() != null) user.setGender(params.getGender());
                userRepository.save(user);
                return Result.success(user);
            }).orElse(Result.error("用户不存在"));
        } catch (Exception e) {
            return Result.error(401, "token无效");
        }
    }
}
