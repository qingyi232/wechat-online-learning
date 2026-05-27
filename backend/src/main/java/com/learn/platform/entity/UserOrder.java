package com.learn.platform.entity;

import lombok.Data;
import javax.persistence.*;
import java.util.Date;

@Data
@Entity
@Table(name = "user_order")
public class UserOrder {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Integer id;

    @Column(length = 100)
    private String openid;

    private Integer courseId;

    private Integer payStatus; // 0未支付 1已支付

    private Integer userId;

    @Column(length = 100)
    private String mobile;

    @Temporal(TemporalType.TIMESTAMP)
    private Date createTime;

    private Float price;

    @PrePersist
    protected void onCreate() {
        createTime = new Date();
        if (payStatus == null) payStatus = 0;
    }
}
