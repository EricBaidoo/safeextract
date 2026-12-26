class Incident:
    def __init__(self, location: str, incident_type: str):
        self.location = location
        self.incident_type = incident_type

    def summary(self) -> str:
        return f"{self.incident_type.upper()} at {self.location}"


fire = Incident("Kumasi Central Market", "fire")
flood = Incident("Accra Kaneshie", "flood")

print(fire.summary())
print(flood.summary())
print(Incident.summary(fire))
print(fire.__dict__)

same = fire
same.location = "Tema"
print(fire.location)
