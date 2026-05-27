package com.learn.platform.entity;

import lombok.Data;
import javax.persistence.*;

@Data
@Entity
@Table(name = "category")
public class Category {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Integer id;

    @Column(length = 50)
    private String name;

    private Integer parentId = 0;

    private Integer sortOrder = 0;

    @Column(length = 255)
    private String icon;
}
