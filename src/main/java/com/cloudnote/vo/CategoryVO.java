package com.cloudnote.vo;

import lombok.Data;
import java.time.LocalDateTime;

/**
 * 分类视图对象
 */
@Data
public class CategoryVO {
    private Integer categoryId;
    private String name;
    private Integer userId;
    private Integer count;  // 笔记数量
    private LocalDateTime createdAt;
    private LocalDateTime updatedAt;
}
