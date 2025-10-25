
import frappe
from frappe.custom.doctype.custom_field.custom_field import create_custom_fields

def run():
    custom_fields = {
        "Sales Order": [
            {"fieldname": "project_number", "label": "Project Number", "fieldtype": "Data", "insert_after": "delivery_date"},
            {"fieldname": "customer_contact_person", "label": "Customer Contact Person", "fieldtype": "Link", "options": "Contact", "insert_after": "project_number"},
            {"fieldname": "type_of_cargo", "label": "Type of Cargo", "fieldtype": "Select", "options": "Sea
Air
Land", "insert_after": "customer_contact_person"}
        ],
        "Delivery Note": [
            {"fieldname": "physical_delivery_note_no", "label": "Physical Delivery Note No", "fieldtype": "Data", "insert_after": "set_target_warehouse"},
            {"fieldname": "subcontractor", "label": "Subcontractor", "fieldtype": "Link", "options": "Supplier", "insert_after": "customer_name"}
        ],
        "Purchase Invoice": [
            {"fieldname": "linked_delivery_trip", "label": "Linked Delivery Trip", "fieldtype": "Link", "options": "Delivery Trip", "insert_after": "is_subcontracted"}
        ]
    }
    create_custom_fields(custom_fields, update=True)
