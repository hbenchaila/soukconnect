# Prédictions · TP4 (IA éteinte)

| Besoin de SoukConnect | Structure choisie | Opération dominante | Complexité prédite |
|---|---|---|---|
| Annuler la dernière modification du panier | Pile (`list`) | `append` / `pop()` en fin de liste | O(1) (amorti pour append) |
| Préparer les commandes dans l'ordre d'arrivée | File (`collections.deque`) | `append()` / `popleft()` aux deux extrémités | O(1) |
| Retrouver un produit par sa référence (SKU) | `dict` indexé par SKU | Recherche par clé (hachage) | O(1) en moyenne, O(n) au pire |
| Retirer le premier élément d'une liste Python (`list.pop(0)`) | — | Décalage des n-1 éléments restants | O(n) |

Prédiction : si la recherche linéaire prend 1 unité pour 1 000 produits, elle prendra 100 unités pour 100 000.

| n | linéaire (ms) | index (ms) | pop(0) (ms) | popleft (ms) |
|---:|---:|---:|---:|---:|
| 1 000 | 0,03386 | 0,00009 | 0,07640 | 0,02970 |
| 10 000 | 0,37817 | 0,00009 | 88,10320 | 0,46830 |
| 100 000 | 5,82346 | 0,00009 | 9 196,55170 | 3,74800 |

**1. Facteurs quand n est multiplié par 10**

| Colonne | 1 000 → 10 000 | 10 000 → 100 000 | Conforme ? |
|---|---:|---:|---|
| linéaire | ×11 | ×15 | Oui : O(n), ×10 attendu |
| index | ×1 | ×1 | Oui : O(1) |
| pop(0) | ×1 153 | ×104 | Oui : O(n²) au total, ×100 attendu |
| popleft | ×16 | ×8 | Oui : O(n) au total, ×10 attendu |

Les écarts viennent du cache et du bruit de mesure. Pour `pop(0)`, ma prédiction « O(n) » doit être précisée : O(n) **par opération**, donc O(n²) pour vider la liste.

**2. Pourquoi vider avec `pop(0)` est si lent**

Un seul `pop(0)` décale les n−1 éléments restants, ce qui est invisible. Mais vider la liste répète l'opération n fois : (n−1) + (n−2) + … + 1 = n(n−1)/2 déplacements, soit **O(n²)**. À n = 100 000, cela fait environ 5 milliards de déplacements (~9 s). `deque.popleft()` ne déplace rien : O(1) par retrait, donc O(n) au total (~3,7 ms).