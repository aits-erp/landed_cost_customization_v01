
# import frappe
# from frappe.utils import flt

# from erpnext.buying.doctype.purchase_order.purchase_order import PurchaseOrder
# from erpnext.controllers.taxes_and_totals import (
#     calculate_taxes_and_totals as StandardTaxesAndTotals,
# )


# def allocate_service_charges(doc):
#     """Allocate service charges proportionally across Purchase Order items."""

#     items = doc.get("items") or []
#     charges = doc.get("custom_service_charges") or []

#     total_charges = sum(flt(row.amount) for row in charges)
#     total_item_value = sum(
#         flt(row.qty) * flt(row.rate) for row in items
#     )

#     allocated_total = 0

#     for index, item in enumerate(items):
#         if not total_item_value or not total_charges:
#             allocated = 0

#         elif index == len(items) - 1:
#             # Assign rounding difference to the last item
#             allocated = total_charges - allocated_total

#         else:
#             item_value = flt(item.qty) * flt(item.rate)
#             allocated = total_charges * item_value / total_item_value
#             allocated = flt(
#                 allocated,
#                 item.precision("custom_service_charges")
#             )
#             allocated_total += allocated

#         item.custom_service_charges = allocated


# class ServiceChargeTaxesAndTotals(StandardTaxesAndTotals):

#     def calculate_item_values(self):
#         # Run standard ERPNext item calculation first
#         super().calculate_item_values()

#         for item in self.doc.items:
#             service_charge = flt(item.custom_service_charges)

#             item.amount = flt(
#                 item.amount + service_charge,
#                 item.precision("amount")
#             )

#             item.net_amount = flt(
#                 item.net_amount + service_charge,
#                 item.precision("net_amount")
#             )

#             # Recalculate company currency amounts
#             self._set_in_company_currency(
#                 item,
#                 ["amount", "net_amount"]
#             )


# class CustomPurchaseOrder(PurchaseOrder):

#     def calculate_taxes_and_totals(self):
#         allocate_service_charges(self)

#         # Run standard ERPNext taxes and totals with our custom item calculation
#         ServiceChargeTaxesAndTotals(self)



# import frappe
# from frappe.utils import flt

# from erpnext.buying.doctype.purchase_order.purchase_order import PurchaseOrder
# from erpnext.stock.doctype.purchase_receipt.purchase_receipt import PurchaseReceipt
# from erpnext.accounts.doctype.purchase_invoice.purchase_invoice import PurchaseInvoice
# from erpnext.selling.doctype.sales_order.sales_order import SalesOrder
# from erpnext.accounts.doctype.sales_invoice.sales_invoice import SalesInvoice

# from erpnext.controllers.taxes_and_totals import (
#     calculate_taxes_and_totals as StandardTaxesAndTotals,
# )


# def allocate_service_charges(doc):
#     """Allocate service charges proportionally across document items."""

#     items = doc.get("items") or []
#     charges = doc.get("custom_service_charges") or []

#     total_charges = sum(flt(row.amount) for row in charges)

#     total_item_value = sum(
#         flt(row.qty) * flt(row.rate) for row in items
#     )

#     allocated_total = 0

#     for index, item in enumerate(items):

#         if not total_item_value or not total_charges:
#             allocated = 0

#         elif index == len(items) - 1:
#             # Assign rounding difference to the last item
#             allocated = total_charges - allocated_total

#         else:
#             item_value = flt(row.qty) * flt(row.rate)

#             allocated = total_charges * item_value / total_item_value

#             allocated = flt(
#                 allocated,
#                 item.precision("custom_service_charges")
#             )

#             allocated_total += allocated

#         item.custom_service_charges = allocated


# class ServiceChargeTaxesAndTotals(StandardTaxesAndTotals):

#     def calculate_item_values(self):
#         # Run standard ERPNext item calculation first
#         super().calculate_item_values()

#         for item in self.doc.items:

#             service_charge = flt(item.custom_service_charges)

#             item.amount = flt(
#                 item.amount + service_charge,
#                 item.precision("amount")
#             )

#             item.net_amount = flt(
#                 item.net_amount + service_charge,
#                 item.precision("net_amount")
#             )

#             # Recalculate company currency amounts
#             self._set_in_company_currency(
#                 item,
#                 ["amount", "net_amount"]
#             )


# class CustomPurchaseOrder(PurchaseOrder):

#     def calculate_taxes_and_totals(self):
#         allocate_service_charges(self)
#         ServiceChargeTaxesAndTotals(self)


# class CustomPurchaseReceipt(PurchaseReceipt):

#     def calculate_taxes_and_totals(self):
#         allocate_service_charges(self)
#         ServiceChargeTaxesAndTotals(self)


# class CustomPurchaseInvoice(PurchaseInvoice):

#     def calculate_taxes_and_totals(self):
#         allocate_service_charges(self)
#         ServiceChargeTaxesAndTotals(self)


# class CustomSalesOrder(SalesOrder):

#     def calculate_taxes_and_totals(self):
#         allocate_service_charges(self)

#         # Run standard ERPNext taxes and totals
#         ServiceChargeTaxesAndTotals(self)

#         # Preserve standard Sales Order calculations
#         self.calculate_commission()
#         self.calculate_contribution()

# class CustomSalesInvoice(SalesInvoice):

#     def calculate_taxes_and_totals(self):
#         allocate_service_charges(self)

#         # Run standard ERPNext taxes and totals
#         ServiceChargeTaxesAndTotals(self)

#         # Preserve standard Sales Invoice calculations
#         self.calculate_commission()
#         self.calculate_contribution()



import frappe
from frappe.utils import flt

from erpnext.buying.doctype.purchase_order.purchase_order import PurchaseOrder
from erpnext.stock.doctype.purchase_receipt.purchase_receipt import PurchaseReceipt
from erpnext.stock.doctype.delivery_note.delivery_note import DeliveryNote
from erpnext.accounts.doctype.purchase_invoice.purchase_invoice import PurchaseInvoice
from erpnext.selling.doctype.sales_order.sales_order import SalesOrder
from erpnext.accounts.doctype.sales_invoice.sales_invoice import SalesInvoice

from erpnext.controllers.taxes_and_totals import (
    calculate_taxes_and_totals as StandardTaxesAndTotals,
)


def allocate_service_charges(doc):
    """Allocate service charges proportionally across document items."""

    items = doc.get("items") or []
    charges = doc.get("custom_service_charges") or []

    total_charges = sum(flt(row.amount) for row in charges)

    total_item_value = sum(
        flt(item.qty) * flt(item.rate) for item in items
    )

    allocated_total = 0

    for index, item in enumerate(items):

        if not total_item_value or not total_charges:
            allocated = 0

        elif index == len(items) - 1:
            # Assign rounding difference to the last item
            allocated = total_charges - allocated_total

        else:
            item_value = flt(item.qty) * flt(item.rate)

            allocated = total_charges * item_value / total_item_value

            allocated = flt(
                allocated,
                item.precision("custom_service_charges")
            )

            allocated_total += allocated

        item.custom_service_charges = allocated


class ServiceChargeTaxesAndTotals(StandardTaxesAndTotals):

    def calculate_item_values(self):
        # Run standard ERPNext item calculation first
        super().calculate_item_values()

        for item in self.doc.items:

            service_charge = flt(item.custom_service_charges)

            item.amount = flt(
                item.amount + service_charge,
                item.precision("amount")
            )

            item.net_amount = flt(
                item.net_amount + service_charge,
                item.precision("net_amount")
            )

            # Recalculate company currency amounts
            self._set_in_company_currency(
                item,
                ["amount", "net_amount"]
            )


class CustomPurchaseOrder(PurchaseOrder):

    def calculate_taxes_and_totals(self):
        allocate_service_charges(self)
        ServiceChargeTaxesAndTotals(self)


class CustomPurchaseReceipt(PurchaseReceipt):

    def calculate_taxes_and_totals(self):
        allocate_service_charges(self)
        ServiceChargeTaxesAndTotals(self)


class CustomPurchaseInvoice(PurchaseInvoice):

    def calculate_taxes_and_totals(self):
        allocate_service_charges(self)
        ServiceChargeTaxesAndTotals(self)


class CustomDeliveryNote(DeliveryNote):

    def calculate_taxes_and_totals(self):
        allocate_service_charges(self)

        ServiceChargeTaxesAndTotals(self)

        # Preserve standard Delivery Note calculations
        self.calculate_commission()
        self.calculate_contribution()


class CustomSalesOrder(SalesOrder):

    def calculate_taxes_and_totals(self):
        allocate_service_charges(self)

        ServiceChargeTaxesAndTotals(self)

        # Preserve standard Sales Order calculations
        self.calculate_commission()
        self.calculate_contribution()


class CustomSalesInvoice(SalesInvoice):

    def calculate_taxes_and_totals(self):
        allocate_service_charges(self)

        ServiceChargeTaxesAndTotals(self)

        # Preserve standard Sales Invoice calculations
        self.calculate_commission()
        self.calculate_contribution()
