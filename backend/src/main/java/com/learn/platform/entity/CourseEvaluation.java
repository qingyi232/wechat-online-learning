package com.learn.platform.entity;

import lombok.Data;
import javax.persistence.*;
import java.util.Date;

@Data
@Entity
@Table(name = "course_evaluation")
public class CourseEvaluation {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Integer id;

    private Integer userId;

    @Column(length = 100)
    private String openid;

    private Integer star;

    @Column(columnDefinition = "TEXT")
    private String content;

    private Integer courseId;

    @Column(length = 100)
    private String userNickname;

    @Column(length = 255)
    private String userAvatar;

    @Temporal(TemporalType.TIMESTAMP)
    private Date createTime;

    @PrePersist
    protected void onCreate() {
        createTime = new Date();
    }
}
