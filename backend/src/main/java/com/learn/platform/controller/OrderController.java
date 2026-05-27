package com.learn.platform.controller;

import com.learn.platform.common.Result;
import com.learn.platform.repository.UserOrderRepository;
import com.learn.platform.util.JwtUtil;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/api/order")
public class OrderController {

    @Autowired private UserOrderRepository orderRepository;
    @Autowired private JwtUtil jwtUtil;

    @GetMapping("/my")
    public Result<?> myOrders(@RequestHeader("Authorization") String token) {
        try {
            Integer userId = jwtUtil.getUserId(token.replace("Bearer ", ""));
            return Result.success(orderRepository.findByUserId(userId));
        } catch (Exception e) {
            return Result.error(401, "请先登录");
        }
    }
}
