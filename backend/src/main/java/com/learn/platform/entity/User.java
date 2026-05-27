package com.learn.platform.entity;

import lombok.Data;
import javax.persistence.*;
import java.util.Date;

@Data
@Entity
@Table(name = "user")
public class User {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Integer id;

    @Column(length = 100, unique = true)
    private String openid;

    @Column(length = 20)
    private String country;

    @Column(length = 20)
    private String province;

    @Column(length = 20)
    private String city;

    @Column(length = 10)
    private String gender;

    @Column(length = 255)
    private String avatar;

    @Column(length = 100)
    private String name;

    @Column(length = 100)
    private String nickname;

    @Column(length = 100)
    private String mobile;

    private Integer role; // 0学生 1教师 2管理员

    @Column(length = 100)
    private String password;

    @Temporal(TemporalType.TIMESTAMP)
    private Date createTime;

    @Temporal(TemporalType.TIMESTAMP)
    private Date updateTime;

    @PrePersist
    protected void onCreate() {
        createTime = new Date();
        updateTime = new Date();
    }
}
