# Sitio hgs.cl para el VPS (Hostinger / Easypanel).
# 1) Genera el sitio con el mismo comando que usa Vercel (vercel.json).
# 2) Lo sirve con nginx (servidor web) en el puerto 80.
FROM python:3.12-alpine AS build
WORKDIR /src
COPY . .
RUN rm -rf public && python3 _build.py public/prototipo site && cp -r landing/. public/

FROM nginx:stable-alpine
COPY nginx.conf /etc/nginx/conf.d/default.conf
COPY --from=build /src/public /usr/share/nginx/html
EXPOSE 80
