"""Client : représentant un client de la Coopérative."""

import re


class Client:
    _EMAIL_PATTERN = re.compile(
    r"^[^@\s]+@[^@\s]+\.[a-z]{2,}$",
    re.IGNORECASE
)

    def __init__(self, nom, email, ville, est_pro=False):
        if not nom:
            raise ValueError("Le nom du client est obligatoire.")

        if not isinstance(email, str) or not self._EMAIL_PATTERN.match(email):
            raise ValueError("Adresse e-mail invalide.")

        self._nom = nom
        self._email = email.lower()
        self._ville = ville
        self._est_pro = est_pro

    # Propriétés
    @property
    def nom(self):
        """Retourne le nom du client."""
        return self._nom

    @property
    def email(self):
        """Retourne l'adresse e-mail normalisée du client."""
        return self._email

    @property
    def ville(self):
        """Retourne la ville du client."""
        return self._ville

    # Méthode
    def est_pro(self):
        """Retourne True si le client est professionnel."""
        return self._est_pro

    # Méthodes spéciales
    def __eq__(self, other):
        """Compare deux clients selon leur adresse e-mail."""
        if not isinstance(other, Client):
            return NotImplemented
        return self.email == other.email

    def __hash__(self):
        return hash(self.email)
