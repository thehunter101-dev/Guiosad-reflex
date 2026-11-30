from .auth import login_page, register_page
from .calibration import calibration_page
from .catalog import catalog_page
from .dashboard import dashboard_page
from .evaluation import evaluation_page
from .loading import loading_page
from .users import user_management_page

__all__ = [
    "calibration_page",
    "catalog_page",
    "dashboard_page",
    "evaluation_page",
    "loading_page",
    "login_page",
    "register_page",
    "user_management_page",
]
