import frappe
from frappe import _
import json
import hashlib
import hmac
from erpnextapp.payments.ipay.ipay_settings import iPaySettings


@frappe.whitelist(allow_guest=True, methods=['POST'])
def webhook():
	"""Handle iPay webhook notifications"""
	try:
		# Get the raw request data
		payload = frappe.request.get_data()
		headers = frappe.request.headers
		
		# Get signature from headers
		signature = headers.get('X-iPay-Signature') or headers.get('X-Signature')
		if not signature:
			frappe.throw(_("Missing signature in webhook request"))
		
		# Parse payload
		try:
			data = json.loads(payload.decode('utf-8'))
		except json.JSONDecodeError:
			frappe.throw(_("Invalid JSON payload"))
		
		# Get iPay settings
		ipay_settings = get_ipay_settings()
		if not ipay_settings:
			frappe.throw(_("iPay settings not found"))
		
		# Verify signature
		if not ipay_settings.verify_webhook_signature(payload, signature):
			frappe.throw(_("Invalid webhook signature"))
		
		# Process webhook data
		process_webhook_data(data)
		
		return {"status": "success", "message": "Webhook processed successfully"}
		
	except Exception as e:
		frappe.log_error(f"iPay webhook error: {str(e)}", "iPay Webhook Error")
		return {"status": "error", "message": str(e)}


def process_webhook_data(data):
	"""Process webhook data from iPay"""
	payment_reference = data.get('reference')
	status = data.get('status')
	transaction_id = data.get('transaction_id')
	amount = data.get('amount')
	currency = data.get('currency')
	
	if not payment_reference:
		frappe.throw(_("Missing payment reference in webhook data"))
	
	# Find the payment request
	payment_request = frappe.get_doc("Payment Request", {"reference_doctype": "Sales Invoice", "reference_name": payment_reference})
	
	if not payment_request:
		frappe.throw(_("Payment Request not found for reference: {0}").format(payment_reference))
	
	# Update payment request status
	if status == "success":
		payment_request.db_set("status", "Paid")
		payment_request.db_set("transaction_id", transaction_id)
		
		# Create payment entry
		create_payment_entry(payment_request, data)
		
	elif status == "failed":
		payment_request.db_set("status", "Failed")
		
	elif status == "cancelled":
		payment_request.db_set("status", "Cancelled")
	
	# Log the webhook event
	frappe.get_doc({
		"doctype": "Payment Gateway Log",
		"payment_gateway": "iPay",
		"reference_document": payment_request.name,
		"status": status,
		"data": json.dumps(data),
		"transaction_id": transaction_id
	}).insert(ignore_permissions=True)


def create_payment_entry(payment_request, webhook_data):
	"""Create payment entry for successful payment"""
	try:
		# Get payment request details
		payment_request_doc = frappe.get_doc("Payment Request", payment_request.name)
		
		# Create payment entry
		payment_entry = frappe.get_doc({
			"doctype": "Payment Entry",
			"payment_type": "Receive",
			"party_type": payment_request_doc.party_type,
			"party": payment_request_doc.party,
			"paid_amount": webhook_data.get('amount'),
			"received_amount": webhook_data.get('amount'),
			"currency": webhook_data.get('currency'),
			"reference_no": webhook_data.get('transaction_id'),
			"reference_date": frappe.utils.today(),
			"paid_to": get_paid_to_account(),
			"paid_from": get_paid_from_account(),
			"remarks": f"Payment via iPay - {webhook_data.get('transaction_id')}"
		})
		
		payment_entry.insert(ignore_permissions=True)
		payment_entry.submit()
		
		# Link payment entry to payment request
		payment_request_doc.db_set("payment_entry", payment_entry.name)
		
	except Exception as e:
		frappe.log_error(f"Error creating payment entry: {str(e)}", "iPay Payment Entry Error")


def get_paid_to_account():
	"""Get the account to receive payments"""
	# This should be configured based on your chart of accounts
	# For now, using a default account
	return frappe.get_value("Account", {"account_type": "Bank", "is_group": 0}, "name") or "Bank - iPay"


def get_paid_from_account():
	"""Get the account to pay from"""
	# This should be configured based on your chart of accounts
	return frappe.get_value("Account", {"account_type": "Bank", "is_group": 0}, "name") or "Bank - iPay"


def get_ipay_settings():
	"""Get iPay settings"""
	try:
		return frappe.get_doc("iPay Settings", {"enabled": 1})
	except frappe.DoesNotExistError:
		return None
