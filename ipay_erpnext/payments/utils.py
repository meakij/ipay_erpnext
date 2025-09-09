import frappe
from frappe import _


def get_payment_gateway_controller(payment_gateway):
	"""Return payment gateway controller"""
	gateway = frappe.get_doc("Payment Gateway", payment_gateway)
	if gateway.gateway_controller is None:
		try:
			return frappe.get_doc(f"{payment_gateway} Settings")
		except Exception:
			frappe.throw(_("{0} Settings not found").format(payment_gateway))
	else:
		try:
			return frappe.get_doc(gateway.gateway_settings, gateway.gateway_controller)
		except Exception:
			frappe.throw(_("{0} Settings not found").format(payment_gateway))


def validate_currency_for_gateway(payment_gateway, currency):
	"""Validate if currency is supported by the payment gateway"""
	controller = get_payment_gateway_controller(payment_gateway)
	if hasattr(controller, 'validate_transaction_currency'):
		controller.validate_transaction_currency(currency)
	return True


def get_payment_url(payment_gateway, **kwargs):
	"""Get payment URL from payment gateway"""
	controller = get_payment_gateway_controller(payment_gateway)
	if hasattr(controller, 'get_payment_url'):
		return controller.get_payment_url(**kwargs)
	else:
		frappe.throw(_("Payment gateway does not support URL generation"))


def process_payment_gateway_response(payment_gateway, response_data):
	"""Process response from payment gateway"""
	controller = get_payment_gateway_controller(payment_gateway)
	if hasattr(controller, 'process_payment_response'):
		return controller.process_payment_response(response_data)
	else:
		# Default processing
		return {
			"status": "success",
			"data": response_data
		}
