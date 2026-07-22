from dataclasses import dataclass


@dataclass
class Employee:
    timestamp: str
    full_name: str
    email: str
    gender: str
    designation_role: str
    location: str

    biodata_form: str = ""
    id_card_form: str = ""
    employee_declaration_form: str = ""
    acceptance_of_resignation_letter: str = ""
    birth_certificate: str = ""
    waec_neco_certificate: str = ""
    degree_certificate_statement_of_result: str = ""
    national_id: str = ""
    guarantor_form_1: str = ""
    guarantor_form_2: str = ""