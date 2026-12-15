[过渡] 有了数据边界，还需要认证链路把用户身份可靠地带到每一次请求中。CloudNote 使用 BCrypt 和 JWT 配合完成这件事。

用户注册或登录时，后端先通过 BCrypt 校验密码哈希，注册时也不会存储明文密码。校验通过后，后端签发 JWT，当前配置的有效期是 7 天，令牌主题写入用户 ID。前端拿到令牌后，由 Axios 请求拦截器自动添加 `Authorization: Bearer` 请求头。

请求到达后端时，`JwtInterceptor` 先验证令牌是否有效，然后把用户 ID 写入请求属性和 `UserContext`。业务进入 Service 后，再根据当前用户 ID 校验数据所有权。这样，控制器和业务代码都能围绕同一个身份上下文工作。

[停顿] 下方四项是当前已经落地的措施：BCrypt 密码存储、JWT 无状态认证、用户数据隔离，以及 DTO 校验和统一异常处理。这里没有引入 RBAC，因为当前产品模型是个人用户而非多角色组织。

要点：BCrypt 校验；JWT 7 天配置；Axios Bearer 请求头；JwtInterceptor 与 UserContext；不宣称 RBAC。

时长：1 分 20 秒

资料依据：`sources/cloudnote_project_source.md` 第 2.1、5 节；`UserServiceImpl.java`；`JwtUtil.java`；`JwtInterceptor.java`；`front_end/src/utils/request.js`。