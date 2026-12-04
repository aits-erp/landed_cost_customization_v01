app_name = "landed_cost_calculation"
app_title = "Landed Cost Calculation"
app_publisher = "Sukku"
app_description = "Landed Cost Calculation for ERPNext"
app_email = "sukeshanee@gmail.com"
app_license = "mit"

# Apps
# ------------------


# fixtures = [
#     {
#         "dt": "Custom Field",
#         "filters": [
#             ["fieldname", "in", [
#                 "custom_other_charges",
#                 "custom_other_charges_",
#                 "custom_service_charges"
#             ]],
#             ["fieldtype", "in", [
#                 "Section Break",
#                 "Table"
#             ]],
#             ["dt", "in", [
#                 "Purchase Order",
#                 "Purchase Receipt",
#                 "Purchase Invoice",
#                 "Sales Order",
#                 "Sales Invoice",
#                 "Delivery Note"
#             ]]
#         ]
#     }
# ]


fixtures = [
    # Existing fixtures: Parent DocType fields
    {
        "dt": "Custom Field",
        "filters": [
            ["fieldname", "in", [
                "custom_other_charges",
                "custom_other_charges_",
                "custom_service_charges"
            ]],
            ["fieldtype", "in", [
                "Section Break",
                "Table"
            ]],
            ["dt", "in", [
                "Purchase Order",
                "Purchase Receipt",
                "Purchase Invoice",
                "Sales Order",
                "Sales Invoice",
                "Delivery Note"
            ]]
        ]
    },

    # New fixtures: Item-level Service Charges Currency fields
    {
        "dt": "Custom Field",
        "filters": [
            ["name", "in", [
                "Purchase Order Item-custom_service_charges",
                "Purchase Receipt Item-custom_service_charges",
                "Purchase Invoice Item-custom_service_charges",
                "Sales Order Item-custom_service_charges",
                "Sales Invoice Item-custom_service_charges",
                "Delivery Note Item-custom_service_charges"
            ]]
        ]
    }
]



doctype_js = {
    "Purchase Order": "public/js/purchase_order.js",
    "Purchase Receipt": "public/js/purchase_receipt.js",
    "Purchase Invoice": "public/js/purchase_invoice.js",
    "Sales Order": "public/js/sales_order.js",
    "Sales Invoice": "public/js/sales_invoice.js",
    "Delivery Note": "public/js/delivery_note.js",

}

# doc_events = {
#     "Purchase Order": {
#         "validate": "landed_cost_calculation.overrides.purchase_order.update_service_charge_amount"
#     }
# }

override_doctype_class = {
    "Purchase Order": "landed_cost_calculation.overrides.purchase_order.CustomPurchaseOrder",
    "Purchase Receipt": "landed_cost_calculation.overrides.purchase_order.CustomPurchaseReceipt",
    "Purchase Invoice": "landed_cost_calculation.overrides.purchase_order.CustomPurchaseInvoice",
    "Sales Order": "landed_cost_calculation.overrides.purchase_order.CustomSalesOrder",
    "Sales Invoice": "landed_cost_calculation.overrides.purchase_order.CustomSalesInvoice",
    "Delivery Note": "landed_cost_calculation.overrides.purchase_order.CustomDeliveryNote"



}

app_include_js = [
    "/assets/landed_cost_calculation/js/service_charge_currency.js"
]

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "landed_cost_calculation",
# 		"logo": "/assets/landed_cost_calculation/logo.png",
# 		"title": "Landed Cost Calculation",
# 		"route": "/landed_cost_calculation",
# 		"has_permission": "landed_cost_calculation.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/landed_cost_calculation/css/landed_cost_calculation.css"
# app_include_js = "/assets/landed_cost_calculation/js/landed_cost_calculation.js"

# include js, css files in header of web template
# web_include_css = "/assets/landed_cost_calculation/css/landed_cost_calculation.css"
# web_include_js = "/assets/landed_cost_calculation/js/landed_cost_calculation.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "landed_cost_calculation/public/scss/website"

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

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "landed_cost_calculation/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "landed_cost_calculation.utils.jinja_methods",
# 	"filters": "landed_cost_calculation.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "landed_cost_calculation.install.before_install"
# after_install = "landed_cost_calculation.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "landed_cost_calculation.uninstall.before_uninstall"
# after_uninstall = "landed_cost_calculation.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "landed_cost_calculation.utils.before_app_install"
# after_app_install = "landed_cost_calculation.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "landed_cost_calculation.utils.before_app_uninstall"
# after_app_uninstall = "landed_cost_calculation.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "landed_cost_calculation.notifications.get_notification_config"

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
# 	}
# }

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"landed_cost_calculation.tasks.all"
# 	],
# 	"daily": [
# 		"landed_cost_calculation.tasks.daily"
# 	],
# 	"hourly": [
# 		"landed_cost_calculation.tasks.hourly"
# 	],
# 	"weekly": [
# 		"landed_cost_calculation.tasks.weekly"
# 	],
# 	"monthly": [
# 		"landed_cost_calculation.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "landed_cost_calculation.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "landed_cost_calculation.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "landed_cost_calculation.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["landed_cost_calculation.utils.before_request"]
# after_request = ["landed_cost_calculation.utils.after_request"]

# Job Events
# ----------
# before_job = ["landed_cost_calculation.utils.before_job"]
# after_job = ["landed_cost_calculation.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"landed_cost_calculation.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

# Translation
# ------------
# List of apps whose translatable strings should be excluded from this app's translations.
# ignore_translatable_strings_from = []

