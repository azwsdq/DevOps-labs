#В качестве базового образа укажите maven:3.8.5-openjdk-17-slim
FROM maven:3.8.5-openjdk-17-slim
#Задайте рабочую директорию /app
WORKDIR /app
#Скопируйте pom.xml и src/ в рабочую директорию
COPY pom.xml ./
COPY src/ ./src/
#Выполните команду mvn clean package -DskipTests для сборки приложения в jar-файл. После этого в каталоге /app/target/ появится jar-файл
RUN mvn clean package -DskipTests
#Скопируйте этот файл в рабочий каталог: cp /app/target/*.jar app.jar
RUN cp /app/target/*.jar app.jar
#Укажите точку входа в приложение с аргументами java, -jar, app.jar
ENTRYPOINT [ "java", "-jar", "app.jar" ]
