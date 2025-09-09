import frappe
from frappe import _


def after_install():
	"""After install tasks"""
	create_payment_gateway()
	create_currency_if_not_exists()
	create_default_ipay_settings()


def create_payment_gateway():
	"""Create iPay payment gateway record"""
	if not frappe.db.exists("Payment Gateway", "iPay"):
		payment_gateway = frappe.get_doc({
			"doctype": "Payment Gateway",
			"gateway": "iPay",
			"gateway_controller": "iPay Settings",
			"enabled": 1
		})
		payment_gateway.insert(ignore_permissions=True)
		frappe.db.commit()


def create_currency_if_not_exists():
	"""Create XOF currency if it doesn't exist"""
	if not frappe.db.exists("Currency", "XOF"):
		currency = frappe.get_doc({
			"doctype": "Currency",
			"currency_name": "West African CFA Franc",
			"currency_code": "XOF",
			"symbol": "CFA",
			"fraction": 2,
			"fraction_units": 100,
			"smallest_currency_fraction_value": 0.01
		})
		currency.insert(ignore_permissions=True)
		frappe.db.commit()


def create_default_ipay_settings():
	"""Create default iPay settings"""
	if not frappe.db.exists("iPay Settings", "iPay Settings"):
		ipay_settings = frappe.get_doc({
			"doctype": "iPay Settings",
			"gateway_name": "iPay Settings",
			"enabled": 0,  # Disabled by default, user needs to configure
			"api_url": "https://api.ipay.africa",
			"test_api_url": "https://test-api.ipay.africa",
			"default_currency": "XOF",
			"payment_methods": "Mobile Money\nBank Transfer",
			"description": "iPay payment integration for ERPNext",
			"webhook_url": "https://your-domain.com/api/method/erpnextapp.payments.ipay.webhook",
			"callback_url": "https://your-domain.com/api/method/erpnextapp.payments.ipay.callback",
			"success_url": "https://your-domain.com/payment-success",
			"failure_url": "https://your-domain.com/payment-failure"
		})
		
		# Add supported currencies
		ipay_settings.append("supported_currencies", {
			"currency": "XOF",
			"enabled": 1
		})
		
		ipay_settings.insert(ignore_permissions=True)
		frappe.db.commit()
