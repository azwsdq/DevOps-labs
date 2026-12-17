#В качестве базового образа укажите maven:3.8.5-openjdk-17-slim, как ‘build’
FROM maven:3.8.5-openjdk-17-slim AS build
#Задайте рабочую директорию /app
WORKDIR /app
#Скопируйте pom.xml и src/ в рабочую директорию
COPY pom.xml ./
COPY src/ ./src/
#Выполните команду mvn clean package -DskipTests
RUN mvn clean package -DskipTests

#В качестве базового образа укажите eclipse-temurin:17.0.14_7-jre-jammy
FROM eclipse-temurin:17.0.14_7-jre-jammy
#Задайте рабочую директорию /app
WORKDIR /app
#Скопируйте собранное приложение из стадии ‘build’ в рабочую директорию
COPY --from=build /app/target/*.jar app.jar
#Укажите точку входа в приложение с аргументами java, -jar, app.jar
ENTRYPOINT ["java", "-jar", "app.jar"]
