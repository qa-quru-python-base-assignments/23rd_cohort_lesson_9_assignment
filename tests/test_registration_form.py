from selene.support.conditions import have

from src.pages.RegistrationPage import RegistrationPage


def test_registration_form(browser, student):
    (
        RegistrationPage(browser)
        .open()
        .register_student(student)
        .registered_student_info.should(
            have.texts(
                *student.expected_data_list()
            )
        )
    )
