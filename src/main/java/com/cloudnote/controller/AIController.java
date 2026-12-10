package com.cloudnote.controller;

import com.cloudnote.common.Result;
import io.swagger.annotations.Api;
import io.swagger.annotations.ApiOperation;
import lombok.extern.slf4j.Slf4j;
import org.springframework.http.*;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.client.RestTemplate;

import java.util.*;

/**
 * AI 助手控制器
 * 作为代理转发 AI API 请求，解决前端 CORS 问题
 */
@Api(tags = "AI 助手管理")
@RestController
@RequestMapping("/ai")
@Slf4j
public class AIController {

    private final RestTemplate restTemplate = new RestTemplate();

    /**
     * AI 聊天接口（统一代理）
     */
    @ApiOperation("AI 聊天")
    @PostMapping("/chat")
    public Result<Map<String, Object>> chat(@RequestBody Map<String, Object> request) {
        try {
            String provider = (String) request.get("provider");
            String apiKey = (String) request.get("apiKey");
            String model = (String) request.get("model");
            List<Map<String, String>> messages = (List<Map<String, String>>) request.get("messages");

            log.info("AI 请求 - Provider: {}, Model: {}", provider, model);

            // 根据不同提供商调用不同的 API
            String responseContent;
            switch (provider) {
                case "zhipu":
                    responseContent = callZhipuAI(apiKey, model, messages);
                    break;
                case "siliconflow":
                    responseContent = callSiliconFlow(apiKey, model, messages);
                    break;
                case "groq":
                    responseContent = callGroq(apiKey, model, messages);
                    break;
                default:
                    return Result.error("不支持的 AI 提供商: " + provider);
            }

            Map<String, Object> result = new HashMap<>();
            result.put("content", responseContent);
            result.put("model", model);
            result.put("provider", provider);

            return Result.success(result);

        } catch (Exception e) {
            log.error("AI 调用失败", e);
            return Result.error("AI 调用失败: " + e.getMessage());
        }
    }

    /**
     * 调用智谱 AI
     */
    private String callZhipuAI(String apiKey, String model, List<Map<String, String>> messages) {
        String url = "https://open.bigmodel.cn/api/paas/v4/chat/completions";

        HttpHeaders headers = new HttpHeaders();
        headers.setContentType(MediaType.APPLICATION_JSON);
        headers.set("Authorization", "Bearer " + apiKey);

        Map<String, Object> body = new HashMap<>();
        body.put("model", model);
        body.put("messages", messages);
        body.put("temperature", 0.7);
        body.put("max_tokens", 2048);

        HttpEntity<Map<String, Object>> entity = new HttpEntity<>(body, headers);
        ResponseEntity<Map> response = restTemplate.exchange(url, HttpMethod.POST, entity, Map.class);

        Map<String, Object> responseBody = response.getBody();
        if (responseBody != null && responseBody.containsKey("choices")) {
            List<Map<String, Object>> choices = (List<Map<String, Object>>) responseBody.get("choices");
            if (!choices.isEmpty()) {
                Map<String, Object> message = (Map<String, Object>) choices.get(0).get("message");
                return (String) message.get("content");
            }
        }

        throw new RuntimeException("智谱 AI 返回格式错误");
    }

    /**
     * 调用硅基流动
     */
    private String callSiliconFlow(String apiKey, String model, List<Map<String, String>> messages) {
        String url = "https://api.siliconflow.cn/v1/chat/completions";

        HttpHeaders headers = new HttpHeaders();
        headers.setContentType(MediaType.APPLICATION_JSON);
        headers.set("Authorization", "Bearer " + apiKey);

        Map<String, Object> body = new HashMap<>();
        body.put("model", model);
        body.put("messages", messages);
        body.put("temperature", 0.7);
        body.put("max_tokens", 2048);
        body.put("stream", false);

        HttpEntity<Map<String, Object>> entity = new HttpEntity<>(body, headers);
        ResponseEntity<Map> response = restTemplate.exchange(url, HttpMethod.POST, entity, Map.class);

        Map<String, Object> responseBody = response.getBody();
        if (responseBody != null && responseBody.containsKey("choices")) {
            List<Map<String, Object>> choices = (List<Map<String, Object>>) responseBody.get("choices");
            if (!choices.isEmpty()) {
                Map<String, Object> message = (Map<String, Object>) choices.get(0).get("message");
                return (String) message.get("content");
            }
        }

        throw new RuntimeException("硅基流动返回格式错误");
    }

    /**
     * 调用 Groq
     */
    private String callGroq(String apiKey, String model, List<Map<String, String>> messages) {
        String url = "https://api.groq.com/openai/v1/chat/completions";

        HttpHeaders headers = new HttpHeaders();
        headers.setContentType(MediaType.APPLICATION_JSON);
        headers.set("Authorization", "Bearer " + apiKey);

        Map<String, Object> body = new HashMap<>();
        body.put("model", model);
        body.put("messages", messages);
        body.put("temperature", 0.7);
        body.put("max_tokens", 2048);

        HttpEntity<Map<String, Object>> entity = new HttpEntity<>(body, headers);
        ResponseEntity<Map> response = restTemplate.exchange(url, HttpMethod.POST, entity, Map.class);

        Map<String, Object> responseBody = response.getBody();
        if (responseBody != null && responseBody.containsKey("choices")) {
            List<Map<String, Object>> choices = (List<Map<String, Object>>) responseBody.get("choices");
            if (!choices.isEmpty()) {
                Map<String, Object> message = (Map<String, Object>) choices.get(0).get("message");
                return (String) message.get("content");
            }
        }

        throw new RuntimeException("Groq 返回格式错误");
    }
}
