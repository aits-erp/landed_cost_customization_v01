
/* =====================================================
   PURCHASE RECEIPT - SERVICE CHARGE CUSTOMIZATION
   ===================================================== */


// 1. Extend ERPNext standard item calculation
// Add allocated service charges to Amount.
// Original Rate remains unchanged.

if (
    erpnext.taxes_and_totals &&
    !erpnext.taxes_and_totals.prototype._purchase_receipt_service_charge_override
) {
    const original_calculate_item_values =
        erpnext.taxes_and_totals.prototype.calculate_item_values;

    erpnext.taxes_and_totals.prototype.calculate_item_values = function () {

        // Run standard ERPNext calculation first
        original_calculate_item_values.apply(this, arguments);

        // Apply only to Purchase Receipt
        if (this.frm.doc.doctype !== "Purchase Receipt") {
            return;
        }

        (this.frm.doc.items || []).forEach(item => {

            const allocated_charge = flt(
                item.custom_service_charges
            );

            // Add allocated service charge to Amount
            item.amount = flt(
                item.amount + allocated_charge,
                precision("amount", item)
            );

            // Update Net Amount
            item.net_amount = flt(
                item.net_amount + allocated_charge,
                precision("net_amount", item)
            );

            // Update base currency amounts
            this.set_in_company_currency(
                item,
                ["amount", "net_amount"]
            );
        });
    };

    erpnext.taxes_and_totals.prototype._purchase_receipt_service_charge_override = true;
}


// 2. Purchase Receipt events

frappe.ui.form.on("Purchase Receipt", {

    setup(frm) {

        // Only enabled non-stock Items
        frm.set_query(
            "item_code",
            "custom_service_charges",
            function () {
                return {
                    filters: {
                        is_stock_item: 0,
                        disabled: 0
                    }
                };
            }
        );
    },

    refresh(frm) {
        calculate_purchase_receipt_service_charge_allocation(frm);
    },

    validate(frm) {
        calculate_purchase_receipt_service_charge_allocation(frm);
    },

    items_add(frm) {
        calculate_purchase_receipt_service_charge_allocation(frm);
    },

    items_remove(frm) {
        calculate_purchase_receipt_service_charge_allocation(frm);
    },

    custom_service_charges_add(frm) {
        calculate_purchase_receipt_service_charge_allocation(frm);
    },

    custom_service_charges_remove(frm) {
        calculate_purchase_receipt_service_charge_allocation(frm);
    }

});


// 3. Purchase Receipt Item events

frappe.ui.form.on("Purchase Receipt Item", {

    qty(frm) {
        calculate_purchase_receipt_service_charge_allocation(frm);
    },

    rate(frm) {
        calculate_purchase_receipt_service_charge_allocation(frm);
    }

});


// 4. Other Charges child table events
// Reusing Purchase Order Other Charges DocType

frappe.ui.form.on("Purchase Order Other Charges", {

    amount(frm) {

        calculate_purchase_receipt_service_charge_allocation(frm);
    }

});


// 5. Main proportional allocation function

function calculate_purchase_receipt_service_charge_allocation(frm) {

    if (frm.doc.doctype !== "Purchase Receipt") {
        return;
    }

    const items = frm.doc.items || [];
    const charges = frm.doc.custom_service_charges || [];

    // Calculate total received item value
    // Based on Purchase Receipt Qty x Rate

    let total_item_amount = 0;

    items.forEach(row => {

        total_item_amount +=
            flt(row.qty) * flt(row.rate);

    });


    // Calculate total service charges

    let total_charges = 0;

    charges.forEach(row => {

        total_charges += flt(row.amount);

    });


    let allocated_total = 0;


    // Allocate charges proportionally

    items.forEach((row, index) => {

        let allocated = 0;

        if (total_item_amount > 0 && total_charges > 0) {

            if (index === items.length - 1) {

                // Adjust rounding difference in last item
                allocated = total_charges - allocated_total;

            } else {

                const original_item_amount =
                    flt(row.qty) * flt(row.rate);

                allocated = flt(
                    (original_item_amount / total_item_amount) *
                    total_charges,
                    precision("custom_service_charges", row)
                );

                allocated_total += allocated;
            }
        }

        // Set allocated charge
        row.custom_service_charges = flt(
            allocated,
            precision("custom_service_charges", row)
        );

    });


    // Refresh Purchase Receipt Items
    frm.refresh_field("items");


    // Recalculate Amount, Taxes and Purchase Receipt totals
    frm.trigger("calculate_taxes_and_totals");

}
