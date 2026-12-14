package com.cloudnote.controller;

import com.cloudnote.common.Result;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.transaction.annotation.Transactional;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestAttribute;
import org.springframework.web.bind.annotation.RestController;

import java.sql.Date;
import java.time.LocalDate;
import java.util.*;

@RestController
public class NoteAnalyticsController {
    private final JdbcTemplate db;

    public NoteAnalyticsController(JdbcTemplate db) {
        this.db = db;
    }

    @GetMapping("/note/analytics")
    @Transactional(readOnly = true)
    public Result<Map<String, Object>> overview(@RequestAttribute("userId") Integer userId) {
        Map<String, Object> overview = new LinkedHashMap<>(db.queryForMap(
            "SELECT COUNT(CASE WHEN deleted=0 THEN 1 END) AS total, " +
            "COUNT(CASE WHEN deleted=1 THEN 1 END) AS trash FROM note WHERE user_id=?", userId));
        LocalDate today = db.queryForObject("SELECT CURRENT_DATE", Date.class).toLocalDate();
        LocalDate start = today.minusDays(6);
        Map<String, Object> counts = new LinkedHashMap<>();
        for (Map<String, Object> row : db.queryForList(
            "SELECT DATE_FORMAT(created_at,'%Y-%m-%d') AS day, COUNT(*) AS n FROM note " +
            "WHERE user_id=? AND deleted=0 AND created_at>=? AND created_at<? GROUP BY day",
            userId, Date.valueOf(start), Date.valueOf(today.plusDays(1)))) {
            counts.put((String) row.get("day"), row.get("n"));
        }
        List<Map<String, Object>> days = new ArrayList<>();
        for (int i = 0; i < 7; i++) {
            String day = start.plusDays(i).toString();
            Map<String, Object> item = new LinkedHashMap<>();
            item.put("day", day);
            item.put("count", counts.getOrDefault(day, 0));
            days.add(item);
        }
        overview.put("days", days);
        overview.put("categories", db.queryForList(
            "SELECT c.category_id AS id, COALESCE(c.name,'未分类') AS name, COUNT(*) AS count " +
            "FROM note n LEFT JOIN category c ON c.category_id=n.category_id AND c.user_id=n.user_id " +
            "WHERE n.user_id=? AND n.deleted=0 GROUP BY c.category_id,c.name ORDER BY count DESC,c.category_id", userId));
        return Result.success(overview);
    }
}
