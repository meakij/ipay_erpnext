from . import __version__ as app_version

app_name = "erpnextapp"
app_title = "ERPNext App"
app_publisher = "Your Name"
app_description = "ERPNext App with iPay Payment Integration"
app_icon = "octicon octicon-file-directory"
app_color = "grey"
app_email = "your.email@example.com"
app_license = "MIT"

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/erpnextapp/css/erpnextapp.css"
# app_include_js = "/assets/erpnextapp/js/erpnextapp.js"

# include js, css files in header of web template
# web_include_css = "/assets/erpnextapp/css/erpnextapp.css"
# web_include_js = "/assets/erpnextapp/js/erpnextapp.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "erpnextapp/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
#	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# Installation
# ------------

# before_install = "erpnextapp.install.before_install"
after_install = "erpnextapp.install.after_install.after_install"

# Uninstallation
# ------------

# before_uninstall = "erpnextapp.uninstall.before_uninstall"
# after_uninstall = "erpnextapp.uninstall.after_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "erpnextapp.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# DocType Class
# ---------------
# Override standard doctype classes

# override_doctype_class = {
# 	"ToDo": "custom_app.overrides.CustomToDo"
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
#	}
# }

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"erpnextapp.tasks.all"
# 	],
# 	"daily": [
# 		"erpnextapp.tasks.daily"
# 	],
# 	"hourly": [
# 		"erpnextapp.tasks.hourly"
# 	],
# 	"weekly": [
# 		"erpnextapp.tasks.weekly"
# 	]
# 	"monthly": [
# 		"erpnextapp.tasks.monthly"
# 	]
# }

# Testing
# -------

# before_tests = "erpnextapp.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "erpnextapp.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "erpnextapp.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]


# User Data Protection
# --------------------

user_data_fields = [
	{
		"doctype": "{doctype_1}",
		"filter_by": "{filter_by}",
		"redact_fields": ["{field_1}", "{field_2}"],
		"partial": 1,
	},
	{
		"doctype": "{doctype_2}",
		"filter_by": "{filter_by}",
		"partial": 1,
	},
	{
		"doctype": "{doctype_3}",
		"strict": False,
	},
	{
		"doctype": "{doctype_4}"
	}
]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"erpnextapp.auth.validate"
# ]

# Translation
# --------------------------------

# link to translation files
# source_link = "https://github.com/[org_name]/erpnextapp"
# headline = "ERPNext App with iPay Payment Integration"
# sub_heading = "Custom payment integration for ERPNext using iPay aggregator"
# base_template = "templates/base.html"
# source_link = "https://github.com/[org_name]/erpnextapp"
# headline = "ERPNext App with iPay Payment Integration"
# sub_heading = "Custom payment integration for ERPNext using iPay aggregator"
