from src.app.ui import inject_css, render_nav
from src.app.views import render_login


def main() -> None:
    inject_css()
    render_nav()
    render_login()


if __name__ == "__main__":
    main()
