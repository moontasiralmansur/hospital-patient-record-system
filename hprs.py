import json
import os
import random

DATA_FILE = 'data.json'

def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r') as file:
            return json.load(file)
    return []

def save_data(data):
    with open(DATA_FILE, 'w') as file:
        json.dump(data, file, indent=4)

def input_gender():
    while True:
        gender = input("Enter Gender (Male/Female/Other): ").strip().capitalize()
        if gender in ['Male', 'Female', 'Other']:
            return gender
        print("Invalid gender. Please enter 'Male', 'Female', or 'Other'.")

def input_phone():
    while True:
        phone = input("Enter Phone Number (11 digits): ").strip()
        if phone.isdigit() and len(phone) == 11:
            return phone
        print("Invalid phone number. It must be exactly 11 digits.")

def generate_unique_id(patients):
    while True:
        new_id = random.randint(10000, 9999999)
        if not any(str(p.get('id', '')) == str(new_id) for p in patients):
            return new_id

def get_patient_by_id(patients, patient_id):
    for patient in patients:
        if str(patient.get('id', '')) == str(patient_id):
            return patient
    return None

def add_patient(patients):
    print("\n--- Add New Patient Record ---")

    patient_id = generate_unique_id(patients)
    name = input("Enter Patient Name: ").strip()
    age = input("Enter Age: ").strip()
    gender = input_gender()
    phone = input_phone()
    blood_group = input("Enter Blood Group: ").strip()
    diagnosis = input("Enter Diagnosis Details: ").strip()
    treatment = input("Enter Treatment Plan: ").strip()

    patient = {
        "id": patient_id,
        "name": name,
        "age": age,
        "gender": gender,
        "phone": phone,
        "blood_group": blood_group,
        "diagnosis": diagnosis,
        "treatment": treatment
    }

    patients.append(patient)
    save_data(patients)
    print("Patient record added successfully.\n")
    print("Added Patient Information:")
    print(f"ID           : {patient.get('id', '')}")
    print(f"Name         : {patient.get('name', '')}")
    print(f"Age          : {patient.get('age', '')}")
    print(f"Gender       : {patient.get('gender', '')}")
    print(f"Phone        : {patient.get('phone', '')}")
    print(f"Blood Group  : {patient.get('blood_group', '')}")
    print(f"Diagnosis    : {patient.get('diagnosis', '')}")
    print(f"Treatment    : {patient.get('treatment', '')}\n")

def update_patient(patients):
    print("\n--- Update Patient Information ---")
    patient_id = input("Enter Patient ID to modify: ").strip()
    patient = get_patient_by_id(patients, patient_id)

    if not patient:
        print("Patient not found.")
        return

    print(f"\nUpdating record for Patient ID: {patient['id']}")
    print("Leave input blank if you do not wish to change the current value.\n")

    new_name = input(f"Update Patient Name [current: {patient.get('name', '')}]: ").strip()
    if new_name:
        patient['name'] = new_name

    new_age = input(f"Update Patient Age [current: {patient.get('age', '')}]: ").strip()
    if new_age:
        patient['age'] = new_age

    new_gender = input(f"Update Patient Gender [current: {patient.get('gender', '')}]: ").strip().capitalize()
    if new_gender in ['Male', 'Female', 'Other']:
        patient['gender'] = new_gender

    new_phone = input(f"Update Patient Phone Number [current: {patient.get('phone', '')}]: ").strip()
    if new_phone.isdigit() and len(new_phone) == 11:
        patient['phone'] = new_phone

    new_blood_group = input(f"Update Patient Blood Group [current: {patient.get('blood_group', '')}]: ").strip()
    if new_blood_group:
        patient['blood_group'] = new_blood_group

    new_diagnosis = input(f"Update Patient Diagnosis [current: {patient.get('diagnosis', '')}]: ").strip()
    if new_diagnosis:
        patient['diagnosis'] = new_diagnosis

    new_treatment = input(f"Update Patient Treatment Plan [current: {patient.get('treatment', '')}]: ").strip()
    if new_treatment:
        patient['treatment'] = new_treatment

    save_data(patients)
    print("Patient details updated successfully.")

def delete_patient(patients):
    print("\n--- Delete Patient Record ---")
    patient_id = input("Enter Patient ID to delete: ").strip()
    for index, patient in enumerate(patients):
        if str(patient.get('id', '')) == patient_id:
            del patients[index]
            save_data(patients)
            print("Patient record deleted successfully.")
            return
    print("Patient not found.")

def search_patient(patients):
    print("\n--- Search Patient ---")
    patient_id = input("Enter Patient ID to search: ").strip()
    patient = get_patient_by_id(patients, patient_id)
    if patient:
        print("\nPatient Information:")
        print(f"ID           : {patient.get('id', '')}")
        print(f"Name         : {patient.get('name', '')}")
        print(f"Age          : {patient.get('age', '')}")
        print(f"Gender       : {patient.get('gender', '')}")
        print(f"Phone        : {patient.get('phone', '')}")
        print(f"Blood Group  : {patient.get('blood_group', '')}")
        print(f"Diagnosis    : {patient.get('diagnosis', '')}")
        print(f"Treatment    : {patient.get('treatment', '')}\n")
    else:
        print("Patient not found.")

def display_all_patients(patients):
    print("\n--- Displaying All Patient Records ---")
    if not patients:
        print("No patient records found.")
        return
    for patient in patients:
        print("-" * 60)
        print(f"ID           : {patient.get('id', '')}")
        print(f"Name         : {patient.get('name', '')}")
        print(f"Age          : {patient.get('age', '')}")
        print(f"Gender       : {patient.get('gender', '')}")
        print(f"Phone        : {patient.get('phone', '')}")
        print(f"Blood Group  : {patient.get('blood_group', '')}")
        print(f"Diagnosis    : {patient.get('diagnosis', '')}")
        print(f"Treatment    : {patient.get('treatment', '')}")
    print("-" * 60)

def main_menu():
    patients = load_data()
    while True:
        print("\n======== Hospital Patient Record System ========")
        print("1. Add New Patient")
        print("2. Update Existing Patient Record")
        print("3. Delete a Patient Record")
        print("4. Search Patient by ID")
        print("5. View All Patient Records")
        print("6. About")
        print("7. Exit")
        print("================================================")

        choice = input("Select an option (1-7): ").strip()

        if choice == '1':
            add_patient(patients)
        elif choice == '2':
            update_patient(patients)
        elif choice == '3':
            delete_patient(patients)
        elif choice == '4':
            search_patient(patients)
        elif choice == '5':
            display_all_patients(patients)
        elif choice == '6':
            print("\n--- About ---")
            print("Developed by Moontasir Al Mansur at ULAB")
        elif choice == '7':
            print("Thank you for using the Hospital Patient Record System. Exiting...")
            break
        else:
            print("Invalid selection. Please choose a number between 1 and 7.")

if __name__ == "__main__":
    main_menu()