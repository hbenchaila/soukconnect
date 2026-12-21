# Rapport de mesures · TP5

Nom : Benchaila Houssam · Date : 21/12/26 · Machine : processeur ………, mémoire ……… Go, Python 3.14

## 1. Prédictions (écrites AVANT de lancer le script, IA éteinte)

| Opération | Complexité prédite | Temps prédit pour n = 100 000 si n = 1 000 prend 1 unité |
|---|---|---|
| Filtre linéaire d'une fourchette de prix | O(n) | 100 unités |
| Recherche dans l'arbre binaire (prix aléatoires) | O(h)≈ O(log n), O(h + k) pour une fouchette | ≈1.67 unité si k reste petit |
| Liste triée + bisect | O(log n + k) | 1.67 unité si k este petit |
| Construction de l'arbre avec des prix déjà triés | O(n^2) | doubler n multiplie le temps par 4 |

## 2. Mesures

Collez ici le tableau affiché par `python -m mesures.bench_tp5` (médiane de 5 séries).

| n | hauteur de l'arbre | linéaire (ms) | arbre (ms) | bisect (ms) |
|---|---|---|---|---|
| 1 000 | 23 | 0.0779 | 0.0026 | 0.0006 |
| 10 000 | 30 | 0.7255 | 0.0026 | 0.0008 |
| 100 000 | 39 | 11.7068 | 0.0026 | 0.0012 |

![Courbe temps = f(n)](courbe_tp5.png)

## 3. Interprétation (trois phrases au minimum)

1. Prédiction et mesure concordent-elles pour chaque structure ? Citez les rapports de temps mesurés.

- Les mesures confirment globalement les prédictions théoriques : la recherche linéaire augmente avec (n) (temps multiplié par 9,31 puis 16,14), tandis que bisect augmente lentement (×1,33 puis ×1,5) et que l'arbre équilibré reste stable.

2. Quels écarts constatez-vous (constantes, cache, ramasse-miettes, coût des `Decimal`) et comment les expliquez-vous ?
- Les différences entre théorie et mesures s'expliquent par les constantes cachées, le cache processeur, le ramasse-miettes de Python et le coût des comparaisons entre objets Decimal. L'arbre dégénéré présente une complexité de construction (O(n^2)), confirmée par un temps approximativement multiplié par 4 lorsque (n) double.

3. Quelle structure recommandez-vous pour l'écran « produits entre 100 et 300 DH » de SoukConnect, et à quelle condition (équilibrage de l'arbre) ?

- Pour SoukConnect, je recommande une liste triée avec bisect, offrant une recherche en (O(\log n+k)), à condition de maintenir la liste triée. Un arbre équilibré (AVL ou rouge-noir) constitue une alternative si les insertions et modifications de prix sont fréquentes, car il garantit une hauteur en (O(\log n)).