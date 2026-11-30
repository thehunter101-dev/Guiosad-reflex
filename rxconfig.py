import os
import reflex as rx

APP_URL = os.getenv("APP_URL", "http://localhost:8000").rstrip("/")

config = rx.Config(
    app_name="guiospro",
    api_url=APP_URL,
    deploy_url=APP_URL,
    cors_allowed_origins=[APP_URL] if os.getenv("APP_URL") else ["*"],
    plugins=[
        rx.plugins.SitemapPlugin(),
        rx.plugins.RadixThemesPlugin(theme=rx.theme(accent_color="indigo", gray_color="slate", radius="medium")),
    ],
)
