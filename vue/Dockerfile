# Nginx 精简版基础镜像
FROM nginx:alpine

# 拷打包产物到 Nginx 静态目录
COPY dist/ /usr/share/nginx/html/

# 用自定义配置覆盖默认站点
COPY nginx.conf /etc/nginx/conf.d/default.conf

EXPOSE 80