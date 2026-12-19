# Frontend Dockerfile: build with Node, serve with nginx
FROM node:20-alpine AS build

WORKDIR /app

COPY package*.json ./
RUN npm ci

COPY . .
RUN npm run build

# ---- runtime ----
FROM nginx:1.27-alpine AS runtime

# Drop privileges. nginx as non-root needs a writable pid path and cache dirs,
# and the `user` directive only applies to a root master process.
RUN addgroup -g 1000 app && adduser -G app -u 1000 -D -H -s /sbin/nologin app \
    && sed -i -e 's,^pid .*,pid /tmp/nginx.pid;,' -e '/^user /d' /etc/nginx/nginx.conf \
    && chown -R app:app /var/cache/nginx /var/log/nginx

# SPA-friendly nginx config
COPY --chown=app:app nginx.conf /etc/nginx/conf.d/default.conf

# Static assets
COPY --from=build --chown=app:app /app/dist /usr/share/nginx/html

USER app

EXPOSE 8080

HEALTHCHECK --interval=30s --timeout=5s --retries=3 \
    CMD wget -qO- http://127.0.0.1:8080/healthz || exit 1

CMD ["nginx", "-g", "daemon off;"]
