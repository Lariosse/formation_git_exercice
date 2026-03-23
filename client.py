class Client:
    def __init__(self, nom: str, prenom: str, age: int, a_impaye: bool = False):
        self.nom = nom
        self.prenom = prenom
        self.age = age
        self.a_impaye = a_impaye

    def est_majeur(self) -> bool:
        return self.age >= 18

    def est_eligible(self) -> bool:
        return self.est_majeur() and not self.a_impaye


    def __str__(self) -> str:
        return f"{self.prenom} {self.nom} ({self.age} ans)"