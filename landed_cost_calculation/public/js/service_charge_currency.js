
/* =========================================================
   LANDED COST CALCULATION
   COMMON SERVICE CHARGE CURRENCY HANDLING

   Supported DocTypes:
   1. Purchase Order
   2. Purchase Receipt
   3. Purchase Invoice
   4. Sales Order
   5. Sales Invoice
   6. Delivery Note

   Converts ONLY:
   1. Purchase Order Other Charges.amount
   2. Items.custom_service_charges

   Does NOT change:
   - Item Rate
   - Item Quantity
   - Item Amount / Net Amount
   - Existing allocation logic
   ========================================================= */

const SERVICE_CHARGE_DOCTYPES = [
    "Purchase Order",
    "Purchase Receipt",
    "Purchase Invoice",
    "Sales Order",
    "Sales Invoice",
    "Delivery Note"
];


/* =========================================================
   1. SYNC CURRENCY WITH CHILD ROWS
   ========================================================= */

function sync_service_charge_currency_symbol(frm) {

    const currency = frm.doc.currency;

    if (!currency) {
        return;
    }

    // Other Charges
    (frm.doc.custom_service_charges || []).forEach(row => {
        row.currency = currency;
    });

    // Items - Service Charges
    (frm.doc.items || []).forEach(row => {
        row.currency = currency;
    });

    frm.refresh_field("custom_service_charges");
    frm.refresh_field("items");
}


/* =========================================================
   2. CONVERT SERVICE CHARGE AMOUNTS
   ========================================================= */

function convert_service_charge_currency(frm) {

    if (!SERVICE_CHARGE_DOCTYPES.includes(frm.doc.doctype)) {
        return;
    }

    const new_rate = flt(frm.doc.conversion_rate);

    if (new_rate <= 0) {
        return;
    }

    // Initialize previous rate once
    if (frm.__service_charge_previous_rate === undefined) {
        frm.__service_charge_previous_rate = new_rate;
        return;
    }

    const old_rate = flt(frm.__service_charge_previous_rate);

    if (old_rate <= 0 || old_rate === new_rate) {
        sync_service_charge_currency_symbol(frm);
        return;
    }

    // Calculate conversion factor
    const conversion_factor = old_rate / new_rate;


    // -----------------------------------------------------
    // Convert Other Charges Amount
    // -----------------------------------------------------

    (frm.doc.custom_service_charges || []).forEach(row => {

        row.amount = flt(
            flt(row.amount) * conversion_factor,
            precision("amount", row)
        );

    });


    // -----------------------------------------------------
    // Convert Item Service Charges
    // -----------------------------------------------------

    (frm.doc.items || []).forEach(row => {

        row.custom_service_charges = flt(
            flt(row.custom_service_charges) * conversion_factor,
            precision("custom_service_charges", row)
        );

    });


    // Update previous rate
    frm.__service_charge_previous_rate = new_rate;


    // Refresh affected tables
    sync_service_charge_currency_symbol(frm);
}


/* =========================================================
   3. REGISTER EVENTS FOR ALL SIX DOCTYPES
   ========================================================= */

SERVICE_CHARGE_DOCTYPES.forEach(doctype => {

    frappe.ui.form.on(doctype, {

        refresh(frm) {

            // Initialize previous conversion rate
            if (frm.__service_charge_previous_rate === undefined) {

                frm.__service_charge_previous_rate =
                    flt(frm.doc.conversion_rate);

            }

            // Sync currency symbols
            sync_service_charge_currency_symbol(frm);
        },


        currency(frm) {

            // Update child row currency when document currency changes
            sync_service_charge_currency_symbol(frm);
        },


        conversion_rate(frm) {

            // Convert service charge amounts
            convert_service_charge_currency(frm);
        }

    });

});
