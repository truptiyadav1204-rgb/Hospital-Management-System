patients = []   # List to store all patient records



def add_patient():
    print("\n--- Add Patient ---")
    patient_id = input("Enter Patient ID: ")
    name = input("Enter Patient Name: ")
    age = input("Enter Age: ")
    disease = input("Enter Disease: ")

    patient = {
        "id": patient_id,
        "name": name,
        "age": age,
        "disease": disease
    }

    patients.append(patient)
    print("Patient added successfully!\n")


def view_patients():
    print("\n--- All Patients ---")
    if not patients:
        print("No records found.\n")
        return

    for p in patients:
        print(f"ID: {p['id']}, Name: {p['name']}, Age: {p['age']}, Disease: {p['disease']}")
    print()


def search_patient():
    print("\n--- Search Patient ---")
    pid = input("Enter Patient ID to search: ")

    for p in patients:
        if p["id"] == pid:
            print(f"Record Found: ID: {p['id']}, Name: {p['name']}, Age: {p['age']}, Disease: {p['disease']}\n")
            return

    print("Patient not found!\n")


def delete_patient():
    print("\n--- Delete Patient ---")
    pid = input("Enter Patient ID to delete: ")

    for p in patients:
        if p["id"] == pid:
            patients.remove(p)
            print("Patient deleted successfully!\n")
            return

    print("Patient not found!\n")


# ---------------- MAIN MENU ---------------- #

while True:
    print("===== Hospital Management System =====")
    print("1. Add Patient")
    print("2. View All Patients")
    print("3. Search Patient")
    print("4. Delete Patient")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_patient()
    elif choice == "2":
        view_patients()
    elif choice == "3":
        search_patient()
    elif choice == "4":
        delete_patient()
    elif choice == "5":
        print("Thank you! Exiting program...")
        break
    else:
        print("Invalid choice! Please try again.\n")
