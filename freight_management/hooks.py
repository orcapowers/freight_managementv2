
app_name = "freight_management"
app_title = "Freight Management"
app_publisher = "Orca Powers"
app_description = "Freight & logistics workflow for ERPNext"
app_email = "support@orcapowers.example"
app_license = "MIT"
required_apps = ["erpnext"]

doc_events = {
    "Delivery Note": {
        "on_submit": "freight_management.freight_management.doctype.delivery_trip.delivery_trip.auto_create_subcontractor_pi"
    }
}

after_install = "freight_management.setup.after_install.run"
