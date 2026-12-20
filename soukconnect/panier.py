"""Le panier : ce que le client s'apprête à commander."""

from __future__ import annotations

from decimal import Decimal

from soukconnect.client import Client
from soukconnect.produit import ProduitEnStock, verifier_quantite


class LignePanier:
    """Un produit et sa quantité dans le panier."""

    def __init__(self, produit: ProduitEnStock, quantite: int):
        verifier_quantite(quantite)
        self.produit = produit
        self.quantite = quantite

    def sous_total(self) -> Decimal:
        return self.produit.prix * self.quantite

    def __repr__(self) -> str:
        return f"LignePanier({self.produit.sku!r}, quantite={self.quantite})"

class Panier:
    """Le panier d'un client.

    Le panier vérifie la disponibilité mais ne réserve pas le stock :
    la réservation a lieu quand la commande est passée.
    """

    def __init__(self, client: Client):
        self._client = client
        self._lignes: dict[str, LignePanier] = {}  # clé : SKU du produit

    @property
    def client(self) -> Client:
        return self._client

    @property
    def lignes(self) -> tuple[LignePanier, ...]:
        return tuple(self._lignes.values())

    def quantite_de(self, produit: ProduitEnStock) -> int:
        """Quantité de ce produit dans le panier (0 s'il n'y est pas)."""
        ligne = self._lignes.get(produit.sku)
        return ligne.quantite if ligne else 0


    def ajouter(self, produit: ProduitEnStock, quantite: int = 1) -> None:
        """Ajoute ou cumule ; lève StockInsuffisant si le total dépasse le stock."""
        verifier_quantite(quantite)

        total = self.quantite_de(produit) + quantite
        produit.verifier_disponibilite(total)

        self._lignes[produit.sku] = LignePanier(produit, total)


    def retirer(
        self, produit: ProduitEnStock, quantite: int | None = None
    ) -> None:
        """Retire une quantité ou toute la ligne si quantite vaut None."""
        ligne = self._lignes[produit.sku]

        if quantite is None:
            del self._lignes[produit.sku]
            return

        verifier_quantite(quantite)
        reste = ligne.quantite - quantite

        if reste <= 0:
            del self._lignes[produit.sku]
        else:
            self._lignes[produit.sku] = LignePanier(
                ligne.produit, reste
            )

    def changer_quantite(self, produit: ProduitEnStock, quantite: int) -> None:
        """Modifie la quantité d'un produit déjà présent."""
        if produit.sku not in self._lignes:
            raise KeyError(produit.sku)

        # Une quantité entière égale à 0 supprime la ligne.
        if type(quantite) is int and quantite == 0:
            del self._lignes[produit.sku]
            return

        verifier_quantite(quantite)
        produit.verifier_disponibilite(quantite)

        self._lignes[produit.sku] = LignePanier(produit, quantite)

    def nombre_articles(self) -> int:
        """Retourne le nombre total d'unités dans le panier."""
        return sum(
            ligne.quantite for ligne in self._lignes.values()
        )

    def sous_total(self) -> Decimal:
        """Calcule le montant total du panier."""
        return sum(
            (
                ligne.produit.prix * ligne.quantite
                for ligne in self._lignes.values()
            ),
            Decimal("0")
        )

    def est_vide(self) -> bool:
        """Indique si le panier est vide."""
        return not self._lignes

    def vider(self) -> None:
        """Supprime toutes les lignes du panier."""
        self._lignes.clear()
