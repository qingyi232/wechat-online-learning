package com.learn.platform.controller;

import com.learn.platform.common.Result;
import com.learn.platform.entity.ReplyPost;
import com.learn.platform.entity.ThemePost;
import com.learn.platform.repository.ReplyPostRepository;
import com.learn.platform.repository.ThemePostRepository;
import com.learn.platform.util.JwtUtil;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.PageRequest;
import org.springframework.web.bind.annotation.*;

import javax.transaction.Transactional;
import java.util.*;

@RestController
@RequestMapping("/api/forum")
public class ForumController {

    @Autowired private ThemePostRepository themePostRepository;
    @Autowired private ReplyPostRepository replyPostRepository;
    @Autowired private com.learn.platform.repository.UserRepository userRepository;
    @Autowired private JwtUtil jwtUtil;

    @GetMapping("/posts")
    public Result<?> listPosts(
            @RequestParam(defaultValue = "0") int page,
            @RequestParam(defaultValue = "10") int size,
            @RequestParam(required = false) Integer type) {

        Page<ThemePost> postPage;
        if (type != null) {
            postPage = themePostRepository.findByTypeOrderByViewCountDesc(type, PageRequest.of(page, size));
        } else {
            postPage = themePostRepository.findAllByOrderByCreateTimeDesc(PageRequest.of(page, size));
        }

        Map<String, Object> result = new HashMap<>();
        result.put("content", postPage.getContent());
        result.put("totalPages", postPage.getTotalPages());
        result.put("totalElements", postPage.getTotalElements());
        return Result.success(result);
    }

    @GetMapping("/post/{id}")
    public Result<?> getPost(@PathVariable Integer id) {
        return themePostRepository.findById(id).map(post -> {
            post.setViewCount(post.getViewCount() + 1);
            themePostRepository.save(post);

            Map<String, Object> data = new HashMap<>();
            data.put("post", post);
            Page<ReplyPost> replies = replyPostRepository.findByThemeIdOrderByCreateTimeDesc(id, PageRequest.of(0, 20));
            data.put("replies", replies.getContent());
            data.put("replyCount", replies.getTotalElements());
            return Result.success(data);
        }).orElse(Result.error("帖子不存在"));
    }

    @GetMapping("/post/{id}/replies")
    public Result<?> getReplies(
            @PathVariable Integer id,
            @RequestParam(defaultValue = "0") int page,
            @RequestParam(defaultValue = "20") int size) {
        Page<ReplyPost> replies = replyPostRepository.findByThemeIdOrderByCreateTimeDesc(id, PageRequest.of(page, size));
        Map<String, Object> result = new HashMap<>();
        result.put("content", replies.getContent());
        result.put("totalPages", replies.getTotalPages());
        result.put("totalElements", replies.getTotalElements());
        return Result.success(result);
    }

    @PostMapping("/post")
    public Result<?> createPost(@RequestHeader("Authorization") String token, @RequestBody ThemePost post) {
        try {
            String t = token.replace("Bearer ", "");
            Integer userId = jwtUtil.getUserId(t);
            post.setUserId(userId);
            post.setOpenid(jwtUtil.getOpenid(t));
            post.setViewCount(0);
            userRepository.findById(userId).ifPresent(u -> {
                post.setUserNickname(u.getNickname());
                post.setUserAvatar(u.getAvatar());
            });
            themePostRepository.save(post);
            return Result.success(post);
        } catch (Exception e) {
            return Result.error(401, "请先登录");
        }
    }

    @PostMapping("/reply")
    public Result<?> createReply(@RequestHeader("Authorization") String token, @RequestBody ReplyPost reply) {
        try {
            String t = token.replace("Bearer ", "");
            Integer userId = jwtUtil.getUserId(t);
            reply.setUserId(userId);
            reply.setOpenid(jwtUtil.getOpenid(t));
            userRepository.findById(userId).ifPresent(u -> {
                reply.setUserNickname(u.getNickname());
                reply.setUserAvatar(u.getAvatar());
            });
            replyPostRepository.save(reply);
            return Result.success(reply);
        } catch (Exception e) {
            return Result.error(401, "请先登录");
        }
    }

    @Transactional
    @DeleteMapping("/post/{id}")
    public Result<?> deletePost(@PathVariable Integer id, @RequestHeader(value = "Authorization", required = false) String token) {
        try {
            Integer role = 0;
            Integer userId = 0;
            if (token != null && !token.isEmpty()) {
                String t = token.replace("Bearer ", "");
                userId = jwtUtil.getUserId(t);
                role = jwtUtil.getRole(t);
            }
            final Integer finalUserId = userId;
            final Integer finalRole = role;
            return themePostRepository.findById(id).map(post -> {
                if (finalRole < 1 && !post.getUserId().equals(finalUserId)) {
                    return Result.error("无权删除");
                }
                replyPostRepository.deleteByThemeId(id);
                themePostRepository.deleteById(id);
                return Result.success();
            }).orElse(Result.error("帖子不存在"));
        } catch (Exception e) {
            return Result.error(401, "请先登录");
        }
    }

    @DeleteMapping("/reply/{id}")
    public Result<?> deleteReply(@PathVariable Integer id) {
        replyPostRepository.deleteById(id);
        return Result.success();
    }

    @GetMapping("/my")
    public Result<?> myPosts(@RequestHeader("Authorization") String token) {
        try {
            Integer userId = jwtUtil.getUserId(token.replace("Bearer ", ""));
            return Result.success(themePostRepository.findByUserIdOrderByCreateTimeDesc(userId));
        } catch (Exception e) {
            return Result.error(401, "请先登录");
        }
    }
}
