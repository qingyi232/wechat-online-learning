package com.learn.platform.entity;

import lombok.Data;
import javax.persistence.*;
import java.util.Date;

@Data
@Entity
@Table(name = "course")
public class Course {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Integer id;

    private Integer hasFree; // 0免费 1付费

    @Column(length = 100)
    private String name;

    private Integer teacherId;

    @Column(length = 255)
    private String backgroundPicture;

    @Column(columnDefinition = "TEXT")
    private String description;

    private Integer roomId;

    private Integer courseType; // 0录播课 1直播课

    private Integer categoryId;

    @Temporal(TemporalType.TIMESTAMP)
    private Date pushTime;

    @Temporal(TemporalType.TIMESTAMP)
    private Date startTime;

    @Temporal(TemporalType.TIMESTAMP)
    private Date endTime;

    @Column(length = 255)
    private String url;

    private Float price;

    private Integer status; // 0下架 1上架

    private Integer viewCount = 0;

    private Integer studentCount = 0;

    @Temporal(TemporalType.TIMESTAMP)
    private Date createTime;

    @PrePersist
    protected void onCreate() {
        createTime = new Date();
        if (status == null) status = 1;
        if (hasFree == null) hasFree = 0;
        if (courseType == null) courseType = 0;
    }
}
