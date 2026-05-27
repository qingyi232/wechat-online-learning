package com.learn.platform.util;

import com.auth0.jwt.JWT;
import com.auth0.jwt.algorithms.Algorithm;
import com.auth0.jwt.interfaces.DecodedJWT;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.stereotype.Component;

import java.util.Date;

@Component
public class JwtUtil {

    @Value("${jwt.secret}")
    private String secret;

    @Value("${jwt.expiration}")
    private long expiration;

    public String generateToken(Integer userId, Integer role, String openid) {
        return JWT.create()
                .withClaim("userId", userId)
                .withClaim("role", role)
                .withClaim("openid", openid)
                .withExpiresAt(new Date(System.currentTimeMillis() + expiration))
                .sign(Algorithm.HMAC256(secret));
    }

    public DecodedJWT verifyToken(String token) {
        return JWT.require(Algorithm.HMAC256(secret)).build().verify(token);
    }

    public Integer getUserId(String token) {
        return verifyToken(token).getClaim("userId").asInt();
    }

    public Integer getRole(String token) {
        return verifyToken(token).getClaim("role").asInt();
    }

    public String getOpenid(String token) {
        return verifyToken(token).getClaim("openid").asString();
    }
}
