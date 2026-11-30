import reflex as rx

from guiospro.settings import get_settings

config = rx.Config(
    app_name="guiospro",
    api_url="https://telecom-infections-majority-towers.trycloudflare.com",
    vite_allowed_hosts=[".trycloudflare.com"],
    cors_allowed_origins=["*"],
    plugins=[
        rx.plugins.SitemapPlugin(),
        rx.plugins.RadixThemesPlugin(theme=rx.theme(accent_color="indigo", gray_color="slate", radius="medium")),
    ],
)
