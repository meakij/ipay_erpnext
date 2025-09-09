import frappe
from frappe import _
from erpnextapp.payments.ipay.ipay_settings import iPaySettings


def test_ipay_integration():
	"""Test iPay integration functionality"""
	try:
		# Test 1: Check if iPay Settings exists
		if not frappe.db.exists("iPay Settings", "iPay Settings"):
			frappe.throw(_("iPay Settings not found. Please create and configure iPay Settings first."))
		
		ipay_settings = frappe.get_doc("iPay Settings", "iPay Settings")
		
		# Test 2: Validate credentials (if enabled)
		if ipay_settings.enabled:
			try:
				ipay_settings.validate_credentials()
				frappe.msgprint(_("✓ API credentials validation passed"))
			except Exception as e:
				frappe.msgprint(_("✗ API credentials validation failed: {0}").format(str(e)))
		
		# Test 3: Validate currency support
		try:
			ipay_settings.validate_transaction_currency("XOF")
			frappe.msgprint(_("✓ XOF currency validation passed"))
		except Exception as e:
			frappe.msgprint(_("✗ XOF currency validation failed: {0}").format(str(e)))
		
		# Test 4: Check Payment Gateway record
		if frappe.db.exists("Payment Gateway", "iPay"):
			frappe.msgprint(_("✓ Payment Gateway record exists"))
		else:
			frappe.msgprint(_("✗ Payment Gateway record not found"))
		
		# Test 5: Check webhook endpoints
		webhook_url = ipay_settings.webhook_url
		callback_url = ipay_settings.callback_url
		
		if webhook_url and "webhook" in webhook_url:
			frappe.msgprint(_("✓ Webhook URL configured: {0}").format(webhook_url))
		else:
			frappe.msgprint(_("✗ Webhook URL not properly configured"))
		
		if callback_url and "callback" in callback_url:
			frappe.msgprint(_("✓ Callback URL configured: {0}").format(callback_url))
		else:
			frappe.msgprint(_("✗ Callback URL not properly configured"))
		
		frappe.msgprint(_("iPay integration test completed. Check the messages above for any issues."))
		
	except Exception as e:
		frappe.msgprint(_("Test failed with error: {0}").format(str(e)))


@frappe.whitelist()
def run_test():
	"""Run iPay integration test"""
	test_ipay_integration()
	return {"status": "success", "message": "Test completed. Check messages for results."}
