import frappe
from frappe.model.document import Document


class SupportedCurrency(Document):
	def validate(self):
		"""Validate supported currency"""
		if self.currency:
			# Get currency name from Currency doctype
			currency_doc = frappe.get_doc("Currency", self.currency)
			self.currency_name = currency_doc.currency_name
