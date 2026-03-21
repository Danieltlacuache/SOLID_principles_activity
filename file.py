
from abc import ABC, abstractmethod
import json


class Employee:
    """Solo representa datos y lógica de negocio del empleado."""

    def __init__(self, name: str, role: str, base_salary: float):
        self.name = name
        self.role = role
        self.base_salary = base_salary

    def calculate_salary(self) -> float:
        multipliers = {
            "manager": 1.5,
            "developer": 1.2,
            "intern": 0.8,
        }
        return self.base_salary * multipliers.get(self.role, 1.0)



class EmployeeRepository:
    """Responsabilidad única: guardar empleados en archivo."""

    def save_to_file(self, employee: Employee, filename: str):
        with open(filename, "w") as f:
            json.dump(
                {"name": employee.name, "role": employee.role,
                 "salary": employee.calculate_salary()},
                f,
            )



class Notifier(ABC):
    """Abstracción para notificaciones (también apoya DIP)."""

    @abstractmethod
    def send(self, to: str, message: str):
        ...


class EmailNotifier(Notifier):
    """Implementación concreta de notificación por email."""

    def send(self, to: str, message: str):
        import smtplib
        server = smtplib.SMTP("localhost", 1025)
        server.sendmail("[email]", to, message)
        server.quit()


class FullTimeEmployee(Employee):
    """Retorna float, igual que el padre — no rompe el contrato."""

    def calculate_salary(self) -> float:
        return self.base_salary * 1.0


class ContractEmployee(Employee):
    """Valida en __init__, no sorprende en calculate_salary."""

    def __init__(self, name: str, role: str, base_salary: float):
        if base_salary <= 0:
            raise ValueError("Contract employees must have a positive salary")
        super().__init__(name, role, base_salary)

    def calculate_salary(self) -> float:
        return self.base_salary * 1.1


class ReportGenerator(ABC):
    """Clase base — agregar un formato nuevo = crear una subclase nueva."""

    @abstractmethod
    def generate(self, employee: Employee) -> str:
        ...


class TextReport(ReportGenerator):
    def generate(self, employee: Employee) -> str:
        return f"Report: {employee.name} earns {employee.calculate_salary()}"


class HtmlReport(ReportGenerator):
    def generate(self, employee: Employee) -> str:
        return f"<h1>{employee.name}</h1><p>Salary: {employee.calculate_salary()}</p>"


class JsonReport(ReportGenerator):
    def generate(self, employee: Employee) -> str:
        return json.dumps({"name": employee.name, "salary": employee.calculate_salary()})



class ICoder(ABC):
    @abstractmethod
    def code(self) -> str:
        ...


class IManager(ABC):
    @abstractmethod
    def manage_team(self) -> str:
        ...


class IDesigner(ABC):
    @abstractmethod
    def design_ui(self) -> str:
        ...


class IDocWriter(ABC):
    @abstractmethod
    def write_docs(self) -> str:
        ...



class Developer(ICoder, IDocWriter):
    def code(self) -> str:
        return "Writing code"

    def write_docs(self) -> str:
        return "Writing technical docs"


class Manager(IManager):
    def manage_team(self) -> str:
        return "Managing the team"


class TechLead(ICoder, IManager):
    """Combina interfaces según lo que realmente hace."""

    def code(self) -> str:
        return "Writing code"

    def manage_team(self) -> str:
        return "Leading the team"



class Database(ABC):
    """Abstracción — el servicio no sabe ni le importa qué DB se usa."""

    @abstractmethod
    def save(self, data: str) -> str:
        ...


class MySQLDatabase(Database):
    def save(self, data: str) -> str:
        return f"Saved {data} to MySQL"


class PostgresDatabase(Database):
    def save(self, data: str) -> str:
        return f"Saved {data} to Postgres"


class EmployeeService:
    """Depende de abstracciones (Database, Notifier) inyectadas por constructor."""

    def __init__(self, db: Database, notifier: Notifier):
        self.db = db
        self.notifier = notifier

    def hire(self, employee: Employee) -> str:
        self.db.save(employee.name)
        self.notifier.send("[email]", f"Welcome {employee.name}!")
        return f"{employee.name} hired successfully"
