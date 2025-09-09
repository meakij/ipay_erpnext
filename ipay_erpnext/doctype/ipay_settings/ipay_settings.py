import frappe
from frappe.model.document import Document
import requests
import json
import hashlib
import hmac
from frappe import _
from erpnextapp.payments.ipay.ipay_settings import iPaySettings


class iPaySettings(Document):
	def validate(self):
		"""Validate the iPay settings"""
		self.validate_credentials()
		self.validate_currencies()
		
	def validate_credentials(self):
		"""Validate API credentials with iPay"""
		if not self.enabled:
			return
			
		if not all([self.merchant_id, self.api_key, self.api_secret]):
			frappe.throw(_("Please provide all required API credentials"))
			
		# Test API connection
		try:
			self.test_api_connection()
		except Exception as e:
			frappe.throw(_("Failed to validate API credentials: {0}").format(str(e)))
	
	def validate_currencies(self):
		"""Validate supported currencies"""
		if not self.supported_currencies:
			frappe.throw(_("Please add at least one supported currency"))
			
		# Ensure XOF is supported for Niger
		currency_codes = [row.currency for row in self.supported_currencies]
		if "XOF" not in currency_codes:
			frappe.msgprint(_("Warning: XOF currency not found in supported currencies. This is required for Niger."))
	
	def test_api_connection(self):
		"""Test API connection with iPay"""
		api_url = self.test_api_url if self.test_mode else self.api_url
		
		headers = {
			"Authorization": f"Bearer {self.api_key}",
			"Content-Type": "application/json"
		}
		
		# Test endpoint - adjust based on iPay API documentation
		test_url = f"{api_url}/v1/merchant/status"
		
		try:
			response = requests.get(test_url, headers=headers, timeout=10)
			response.raise_for_status()
		except requests.exceptions.RequestException as e:
			raise Exception(f"API connection failed: {str(e)}")
	
	def get_payment_url(self, **kwargs):
		"""Generate payment URL for iPay"""
		# This method will be called by ERPNext's payment system
		amount = kwargs.get('amount')
		currency = kwargs.get('currency', self.default_currency)
		reference = kwargs.get('reference')
		description = kwargs.get('description', 'Payment')
		customer_email = kwargs.get('customer_email')
		customer_phone = kwargs.get('customer_phone')
		
		if not all([amount, reference]):
			frappe.throw(_("Amount and reference are required for payment"))
		
		# Validate currency
		self.validate_transaction_currency(currency)
		
		# Prepare payment data
		payment_data = {
			"merchant_id": self.merchant_id,
			"amount": float(amount),
			"currency": currency,
			"reference": reference,
			"description": description,
			"customer_email": customer_email,
			"customer_phone": customer_phone,
			"callback_url": self.callback_url,
			"webhook_url": self.webhook_url,
			"success_url": self.success_url,
			"failure_url": self.failure_url
		}
		
		# Generate signature
		signature = self.generate_signature(payment_data)
		payment_data["signature"] = signature
		
		# Make API call to iPay
		api_url = self.test_api_url if self.test_mode else self.api_url
		payment_url = f"{api_url}/v1/payments/initiate"
		
		headers = {
			"Authorization": f"Bearer {self.api_key}",
			"Content-Type": "application/json"
		}
		
		try:
			response = requests.post(payment_url, json=payment_data, headers=headers, timeout=30)
			response.raise_for_status()
			
			result = response.json()
			
			if result.get('success'):
				return result.get('payment_url')
			else:
				frappe.throw(_("Failed to create payment: {0}").format(result.get('message', 'Unknown error')))
				
		except requests.exceptions.RequestException as e:
			frappe.throw(_("Payment initiation failed: {0}").format(str(e)))
	
	def validate_transaction_currency(self, currency):
		"""Validate if currency is supported"""
		if not self.supported_currencies:
			frappe.throw(_("No supported currencies configured"))
			
		currency_codes = [row.currency for row in self.supported_currencies]
		if currency not in currency_codes:
			frappe.throw(_("Currency {0} is not supported. Supported currencies: {1}").format(
				currency, ", ".join(currency_codes)
			))
	
	def generate_signature(self, data):
		"""Generate HMAC signature for iPay API"""
		# Create signature string (adjust based on iPay API requirements)
		signature_string = f"{data['merchant_id']}{data['amount']}{data['currency']}{data['reference']}"
		
		# Generate HMAC signature
		signature = hmac.new(
			self.api_secret.encode('utf-8'),
			signature_string.encode('utf-8'),
			hashlib.sha256
		).hexdigest()
		
		return signature
	
	def verify_webhook_signature(self, payload, signature):
		"""Verify webhook signature from iPay"""
		expected_signature = hmac.new(
			self.webhook_secret.encode('utf-8'),
			payload.encode('utf-8'),
			hashlib.sha256
		).hexdigest()
		
		return hmac.compare_digest(signature, expected_signature)
