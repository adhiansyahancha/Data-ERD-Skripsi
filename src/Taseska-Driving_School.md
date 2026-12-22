# Descriptions

Each driving school is identified by its name and the city in which it is located. The year of establishment, telephone number, email address, address, VAT (Value Added Tax) number, and website are also recorded. Many candidates are enrolled in each driving school. One candidate is enrolled in only one driving school. Each candidate is identified by his EMBG (unique citizen identification number), and in addition to it, the name, surname, gender, date of birth, place of birth, telephone number, and e- mail address should be recorded. The date of enrollment in the driving school and the category of vehicles for which the training will be carried out should also be recorded. Each driving instructor in the system should be identified by his code. Apart from that, his EMBG, first name, last name, gender, phone number, and e-mail address should also be recorded. Each instructor works for one driving school. For each driving school, multiple instructors are working. The start and end dates of employment for each instructor need to be recorded. Each training is identified by its unique code. Also, the number of scheduled hours, the category of vehicles, and the price per hour should be recorded. Each training is conducted by one instructor, and each instructor conducts multiple trainings. Each training applies to one and only one candidate. Each candidate corresponds to only one training. Each vehicle is identified by its unique code. Apart from that, the manufacturer, model, type of vehicle, chassis number, year r, year of production, registration plate number, number, engine power [kW], and engine volume [cm3] should also be recorded in the RDB. Each training is carried out with one vehicle, and with each vehicle, several trainings are carried out. Each term within a particular training is identified by its serial number. The date of the session, the time from which the training starts, the time until which the training lasts, as well as information on whether the training was held in that term are also recorded. If the training is not held, information about the reason should be saved. Each training is realized in several terms. Each term, on the other hand, is realized within one training session. Terms are identifying and existentially dependent on the training to which they belong. Each exam is identified by a unique code, and the name of the exam (theory, driving range, city driving) and the price of the exam should be recorded in the system. Each candidate takes multiple exams, and each exam is taken by multiple candidates. It is necessary to record the date of the exam, the time of the exam, the outcome of the exam (passed, failed), the number of negative points, and the serial number of the attempt (the number of times the candidate takes the exam). Each examination committee is identified by its unique identification number. Each examination committee participates in the administration of multiple exams, and one examination committee is responsible for each exam.

# Reference solution

```uml
@startchen

entity DrivingSchool {
    name_ds <<key>>
    city <<key>>
    year_establishment
    ph_number
    VAT
    address
    e_mail
    website
}

entity Candidate {
    embg_k <<key>>
    name_k
    surname_k
    gender_k
    date_of_birth
    place_of_birth
    ph_number_k
    e_mail_k
}

entity Instructor {
    code_ins <<key>>
    embg_ins
    name_ins
    surname_ins
    gender_ins
    ph_number_ins
    e_mail_ins
}

entity Training {
    code_t <<key>>
    number_hours
    price_per_hour
    for_category
}

entity Vehicle {
    code_v <<key>>
    chassis_number
    year_of_production
    type_of_vehicle
    manufacturer
    model
    reg_plate_number
    engine_power_k
    engine_volume_ccm
}

entity Term <<weak>> {
    serial_number <<key>>
    date
    time_from
    time_until
    held
    reason
}

entity Exam {
    code_exam <<key>>
    name_exam
    price_exam
}

entity ExaminationCommittee {
    com_id <<key>>
}

relationship is_enrolled_in {
    date_of_registration
    for_category
}

relationship works_for {
    from_date
    to_date
}

relationship conducts {
}

relationship concerns {
}

relationship is_carried_out_with {
}

relationship is_realized_with <<identifying>> {
}

relationship takes {
    date_of_examination
    time_of_exam
    which_time
    outcome
    neg_points
}

relationship participates_in {
}

relationship uses {
}

Candidate -(1,N)- is_enrolled_in
is_enrolled_in -(1,1)- DrivingSchool

Instructor -(1,N)- works_for
works_for -(1,1)- DrivingSchool

Instructor -(1,1)- conducts
conducts -(1,N)- Training

Training -(1,1)- concerns
concerns -(1,1)- Candidate

Training -(1,N)- is_carried_out_with
is_carried_out_with -(1,1)- Vehicle

Training -1- is_realized_with
is_realized_with =N= Term

Candidate -(1,N)- takes
takes -(1,N)- Exam

ExaminationCommittee -(1,1)- participates_in
participates_in -(1,N)- Exam

DrivingSchool -(0,1)- uses
uses -(0,N)- Vehicle

@endchen
```

# Editor's note

The reference model contains entity-relationship that is not exist in original description, that is, `uses Vehicle`.

# Usage Terms

[Tamara Taseska and Ilija Hristoski](https://ojs.uklo.edu.mk/index.php/nhjsr/article/view/366) granted them under [Creative Commons Attribution 4.0 International License](https://creativecommons.org/licenses/by/4.0/)
