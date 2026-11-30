FROM caddy:2-alpine
COPY --from=guiosad_reflex:latest /app/.web/build/client /srv
COPY Caddyfile /etc/caddy/Caddyfile
