package com.cloudnote.mapper;

import com.baomidou.mybatisplus.core.mapper.BaseMapper;
import com.cloudnote.entity.Category;
import com.cloudnote.vo.CategoryVO;
import org.apache.ibatis.annotations.Mapper;
import org.apache.ibatis.annotations.Param;
import org.apache.ibatis.annotations.Select;
import java.util.List;

/**
 * 分类Mapper
 */
@Mapper
public interface CategoryMapper extends BaseMapper<Category> {
    
    /**
     * 获取用户的分类列表（包含笔记数量）
     */
    @Select("SELECT c.category_id as categoryId, c.name, c.user_id as userId, " +
            "c.created_at as createdAt, c.updated_at as updatedAt, " +
            "COUNT(n.note_id) as count " +
            "FROM category c " +
            "LEFT JOIN note n ON c.category_id = n.category_id AND n.deleted = 0 " +
            "WHERE c.user_id = #{userId} " +
            "GROUP BY c.category_id, c.name, c.user_id, c.created_at, c.updated_at " +
            "ORDER BY c.created_at DESC")
    List<CategoryVO> selectCategoriesWithCount(@Param("userId") Integer userId);
}
