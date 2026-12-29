def post_init_hook(env):
    """Paint the existing restaurant tables violet."""
    env["restaurant.table"].search([]).write({"color": "#7C3AED"})
