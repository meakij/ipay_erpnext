import frappe
from frappe import _


@frappe.whitelist()
def setup_guide():
	"""Display setup guide for iPay integration"""
	
	guide = """
	# iPay Integration Setup Guide
	
	## Step 1: Configure iPay Settings
	1. Go to Setup > Integrations > iPay Settings
	2. Fill in the following required fields:
	   - Merchant ID: Your iPay merchant ID
	   - API Key: Your iPay API key  
	   - API Secret: Your iPay API secret
	   - Webhook Secret: Secret for webhook verification
	   - API URL: https://api.ipay.africa
	   - Test API URL: https://test-api.ipay.africa
	
	## Step 2: Configure Currencies
	1. In iPay Settings, add XOF to supported currencies
	2. Set XOF as the default currency
	3. Enable the currency
	
	## Step 3: Configure URLs
	Update these URLs with your actual domain:
	- Webhook URL: https://your-domain.com/api/method/erpnextapp.payments.ipay.webhook
	- Callback URL: https://your-domain.com/api/method/erpnextapp.payments.ipay.callback
	- Success URL: https://your-domain.com/payment-success
	- Failure URL: https://your-domain.com/payment-failure
	
	## Step 4: Enable Payment Gateway
	1. Go to Setup > Integrations > Payment Gateway
	2. Find "iPay" and enable it
	3. Set it as default if needed
	
	## Step 5: Test Integration
	1. Enable Test Mode in iPay Settings
	2. Use test credentials from iPay
	3. Create a test payment request
	4. Verify payment flow works
	
	## Step 6: Go Live
	1. Disable Test Mode
	2. Use production credentials
	3. Update URLs to production domain
	4. Test with real payments
	
	## Troubleshooting
	- Check Payment Gateway Logs for transaction details
	- Verify webhook URLs are accessible
	- Ensure API credentials are correct
	- Check currency configuration
	"""
	
	return {"guide": guide}


@frappe.whitelist()
def check_setup():
	"""Check if iPay integration is properly set up"""
	
	checks = []
	
	# Check 1: iPay Settings exists
	if frappe.db.exists("iPay Settings", "iPay Settings"):
		checks.append({"check": "iPay Settings exists", "status": "✓"})
	else:
		checks.append({"check": "iPay Settings exists", "status": "✗", "action": "Create iPay Settings"})
	
	# Check 2: Payment Gateway exists
	if frappe.db.exists("Payment Gateway", "iPay"):
		checks.append({"check": "Payment Gateway exists", "status": "✓"})
	else:
		checks.append({"check": "Payment Gateway exists", "status": "✗", "action": "Create Payment Gateway"})
	
	# Check 3: XOF currency exists
	if frappe.db.exists("Currency", "XOF"):
		checks.append({"check": "XOF currency exists", "status": "✓"})
	else:
		checks.append({"check": "XOF currency exists", "status": "✗", "action": "Create XOF currency"})
	
	# Check 4: iPay Settings configured
	if frappe.db.exists("iPay Settings", "iPay Settings"):
		ipay_settings = frappe.get_doc("iPay Settings", "iPay Settings")
		if ipay_settings.merchant_id and ipay_settings.api_key and ipay_settings.api_secret:
			checks.append({"check": "iPay Settings configured", "status": "✓"})
		else:
			checks.append({"check": "iPay Settings configured", "status": "✗", "action": "Configure API credentials"})
	
	return {"checks": checks}
