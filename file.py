"""
This module intentionally violates all five SOLID principles.
Use it as a refactoring exercise to apply SOLID properly.
"""

import json
import smtplib


class Employee:
    """Violates SRP: handles data, salary calculation, persistence, AND notifications."""

    def __init__(self, name, role, base_salary):
        self.name = name
        self.role = role
        self.base_salary = base_salary

    def calculate_salary(self):
        # Salary logic embedded directly in the Employee class
        if self.role == "manager":
            return self.base_salary * 1.5
        elif self.role == "developer":
            return self.base_salary * 1.2
        elif self.role == "intern":
            return self.base_salary * 0.8
        return self.base_salary

    def save_to_file(self, filename):
        # Persistence logic mixed into the domain model
        with open(filename, "w") as f:
            json.dump(
                {"name": self.name, "role": self.role, "salary": self.calculate_salary()},
                f,
            )

    def send_welcome_email(self):
        # Notification logic also crammed in here
        server = smtplib.SMTP("localhost", 1025)
        server.sendmail(
            "[email]",
            "[email]",
            f"Welcome {self.name}!",
        )
        server.quit()


class FullTimeEmployee(Employee):
    """Violates LSP: changes the return type contract of calculate_salary."""

    def calculate_salary(self):
        # Returns a string instead of a number — breaks substitutability
        return f"${self.base_salary * 1.0}"


class ContractEmployee(Employee):
    """Violates LSP: raises where the parent never does."""

    def calculate_salary(self):
        if self.base_salary <= 0:
            raise ValueError("Contract employees must have a positive salary")
        return self.base_salary * 1.1


# --- Violates OCP: adding a new report type requires modifying this function ---

def generate_report(employee, report_type):
    """Every new format means editing this function — not open for extension."""
    if report_type == "text":
        return f"Report: {employee.name} earns {employee.calculate_salary()}"
    elif report_type == "html":
        return f"<h1>{employee.name}</h1><p>Salary: {employee.calculate_salary()}</p>"
    elif report_type == "json":
        return json.dumps({"name": employee.name, "salary": employee.calculate_salary()})
    else:
        raise ValueError(f"Unknown report type: {report_type}")


# --- Violates ISP: one fat interface forces implementers to stub unused methods ---

class IWorker:
    """Fat interface — not every worker codes, manages, AND does design."""

    def code(self):
        raise NotImplementedError

    def manage_team(self):
        raise NotImplementedError

    def design_ui(self):
        raise NotImplementedError

    def write_docs(self):
        raise NotImplementedError


class Developer(IWorker):
    def code(self):
        return "Writing code"

    # Forced to implement methods that make no sense for a developer
    def manage_team(self):
        pass  # Not applicable

    def design_ui(self):
        pass  # Not applicable

    def write_docs(self):
        return "Writing technical docs"


class Manager(IWorker):
    def code(self):
        pass  # Not applicable

    def manage_team(self):
        return "Managing the team"

    def design_ui(self):
        pass  # Not applicable

    def write_docs(self):
        pass  # Not applicable


# --- Violates DIP: high-level module depends directly on low-level concrete class ---

class MySQLDatabase:
    """Low-level persistence detail."""

    def connect(self):
        return "Connected to MySQL"

    def save(self, data):
        return f"Saved {data} to MySQL"


class EmployeeService:
    """High-level service tightly coupled to MySQLDatabase — no abstraction layer."""

    def __init__(self):
        # Direct instantiation of a concrete dependency
        self.db = MySQLDatabase()

    def hire(self, employee):
        employee.save_to_file("employees.json")  # also calls SRP-violating method
        self.db.save(employee.name)
        employee.send_welcome_email()
        return f"{employee.name} hired successfully"
