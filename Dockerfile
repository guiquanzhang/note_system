# 使用Maven构建
FROM maven:3.9-eclipse-temurin-17 AS build
WORKDIR /app
COPY pom.xml .
COPY src ./src
RUN mvn clean package -DskipTests

# 运行阶段
FROM eclipse-temurin:17-jre
WORKDIR /app

# 创建上传目录
RUN mkdir -p /app/uploads/avatars /app/uploads/notes

# 复制 JAR 文件
COPY --from=build /app/target/cloudnote-1.0.0.jar app.jar

# 暴露端口
EXPOSE 10000

# 启动应用
ENTRYPOINT ["java", "-jar", "app.jar"]
