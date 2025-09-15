app_name = "softa_landing"
app_title = "Neotec Landing"
app_publisher = "Neotec"
app_description = "Neotec landing pages for a Frappe site"
app_email = "contact@neotec.example"
app_license = "MIT"

# Include assets
app_include_css = ["/assets/softa_landing/css/theme.css"]
app_include_js  = ["/assets/softa_landing/js/site.js"]

# Website settings (optional)
website_route_rules = [
    {"from_route": "/", "to_route": "index"}
]
