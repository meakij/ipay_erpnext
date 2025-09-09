import frappe
from frappe import _
import json


@frappe.whitelist(allow_guest=True, methods=['GET', 'POST'])
def callback():
	"""Handle iPay callback after payment"""
	try:
		# Get callback data from request
		if frappe.request.method == 'GET':
			data = frappe.request.args
		else:
			data = frappe.request.get_json() or frappe.request.form.to_dict()
		
		payment_reference = data.get('reference')
		status = data.get('status')
		transaction_id = data.get('transaction_id')
		
		if not payment_reference:
			frappe.throw(_("Missing payment reference in callback"))
		
		# Find the payment request
		payment_request = frappe.get_doc("Payment Request", {"reference_doctype": "Sales Invoice", "reference_name": payment_reference})
		
		if not payment_request:
			frappe.throw(_("Payment Request not found for reference: {0}").format(payment_reference))
		
		# Update payment request status
		if status == "success":
			payment_request.db_set("status", "Paid")
			payment_request.db_set("transaction_id", transaction_id)
			
			# Redirect to success page
			ipay_settings = get_ipay_settings()
			if ipay_settings and ipay_settings.success_url:
				frappe.local.response["type"] = "redirect"
				frappe.local.response["location"] = ipay_settings.success_url
				return
		
		elif status == "failed":
			payment_request.db_set("status", "Failed")
			
			# Redirect to failure page
			ipay_settings = get_ipay_settings()
			if ipay_settings and ipay_settings.failure_url:
				frappe.local.response["type"] = "redirect"
				frappe.local.response["location"] = ipay_settings.failure_url
				return
		
		# Default response
		return {
			"status": "success",
			"message": "Callback processed successfully",
			"payment_reference": payment_reference,
			"transaction_status": status
		}
		
	except Exception as e:
		frappe.log_error(f"iPay callback error: {str(e)}", "iPay Callback Error")
		return {"status": "error", "message": str(e)}


def get_ipay_settings():
	"""Get iPay settings"""
	try:
		return frappe.get_doc("iPay Settings", {"enabled": 1})
	except frappe.DoesNotExistError:
		return None
