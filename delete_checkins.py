import frappe

# Get all checkins this month
checkins = frappe.get_all('Employee Checkin', filters={'time': ['>=', '2026-03-01']})
print(f"Found {len(checkins)} checkins for this month.")

for c in checkins:
    frappe.delete_doc('Employee Checkin', c.name, ignore_permissions=True, force=1)

frappe.db.commit()
print("Deletion complete.")
