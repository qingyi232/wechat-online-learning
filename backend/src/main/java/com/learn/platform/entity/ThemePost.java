package com.learn.platform.entity;

import lombok.Data;
import javax.persistence.*;
import java.util.Date;

@Data
@Entity
@Table(name = "theme_post")
public class ThemePost {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Integer id;

    @Column(length = 100)
    private String openid;

    @Column(columnDefinition = "TEXT")
    private String content;

    @Column(length = 100)
    private String title;

    private Integer type;

    private Integer viewCount = 0;

    private Integer userId;

    @Column(length = 100)
    private String userNickname;

    @Column(length = 255)
    private String userAvatar;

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
