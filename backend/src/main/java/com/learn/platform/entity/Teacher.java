package com.learn.platform.entity;

import lombok.Data;
import javax.persistence.*;

@Data
@Entity
@Table(name = "teacher")
public class Teacher {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Integer id;

    @Column(length = 255)
    private String avatar;

    @Column(length = 100)
    private String name;

    @Column(length = 100)
    private String education;

    @Column(length = 100)
    private String college;

    private Integer clickCount = 0;

    private Integer studentCount = 0;

    @Column(columnDefinition = "TEXT")
    private String introduction;

    private Integer userId;
}
