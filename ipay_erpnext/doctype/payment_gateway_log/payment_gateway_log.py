import frappe
from frappe.model.document import Document


class PaymentGatewayLog(Document):
	def validate(self):
		"""Validate payment gateway log"""
		if not self.timestamp:
			self.timestamp = frappe.utils.now()
