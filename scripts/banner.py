"""banner.py - the line shown at the foot of each app."""
TEXT = {"listed": "IT helps with sign-in only.",
        "assisted": "IT helps with the platform. The builder maintains the logic.",
        "adopted": "Supported by IT."}

def banner(app):
    return (f"Owner: {app['owner']}. Data: {app['data']}. "
            f"{TEXT[app['level']]}")

if __name__ == "__main__":
    print(banner({"owner": "Operations", "data": "internal", "level": "assisted"}))
