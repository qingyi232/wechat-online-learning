package com.learn.platform.entity;

import lombok.Data;
import javax.persistence.*;
import java.util.Date;

@Data
@Entity
@Table(name = "schedule")
public class Schedule {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Integer id;

    private Integer courseId;

    private Integer teacherId;

    private Integer dayOfWeek; // 1周一 ~ 7周日

    @Column(length = 10)
    private String startTime; // HH:mm

    @Column(length = 10)
    private String endTime; // HH:mm

    @Column(length = 100)
    private String location;

    private Integer weekStart = 1;

    private Integer weekEnd = 16;

    private Integer scheduleType = 0; // 0每周 1单周 2双周

    @Column(length = 20)
    private String semester;

    private Integer status = 1; // 0停课 1正常

    private Integer remindBefore = 15;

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
