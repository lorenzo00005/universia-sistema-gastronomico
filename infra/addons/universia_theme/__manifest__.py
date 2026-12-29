{
    "name": "Universia Theme",
    "version": "17.0.1.0.0",
    "summary": "White and violet look for the Odoo backend and POS",
    "license": "LGPL-3",
    "depends": ["web", "point_of_sale", "pos_restaurant"],
    "assets": {
        "web._assets_primary_variables": [
            ("prepend", "universia_theme/static/src/scss/variables.scss"),
        ],
        "web.assets_backend": ["universia_theme/static/src/scss/backend.scss"],
        "point_of_sale._assets_pos": ["universia_theme/static/src/scss/pos.scss"],
    },
    "post_init_hook": "post_init_hook",
    "installable": True,
}
