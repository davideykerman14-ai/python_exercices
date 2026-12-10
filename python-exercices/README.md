# python-exercices

Exercices du module **Python pour l'analyse de données** (HETIC) : des bases du langage à l'analyse du Titanic et des taxis new-yorkais avec pandas, Matplotlib et Seaborn.

## Contenu

| Dossier | Sujet | Format |
|---|---|---|
| `exercice-01` | Variables et calculs | script |
| `exercice-02` | Conditions : températures, années bissextiles | script |
| `exercice-03` | Listes et boucles : une semaine de températures | script |
| `exercice-04` | Dictionnaires : chiffre d'affaires d'un café | script |
| `exercice-05` | Fonctions et module : `outils.py` + `main.py` | script |
| `exercice-06` | Premier contact avec le Titanic | notebook |
| `exercice-07` | Filtrer et interroger les passagers | notebook |
| `exercice-08` | Nettoyage justifié, export de `titanic_propre.csv` | notebook |
| `exercice-09` | `groupby`, tableaux croisés, `pd.cut` | notebook |
| `exercice-10` | Jointure avec contrôle du nombre de lignes | notebook |
| `exercice-11` | Séries temporelles : un mois de taxis | notebook |
| `exercice-12` | Cinq graphiques, cinq réponses | notebook |

## Installation

```bash
git clone <url-du-depot>
cd python-exercices
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS et Linux
source .venv/bin/activate
pip install -r requirements.txt
```

## Exécution

Les scripts se lancent depuis leur dossier :

```bash
cd exercice-01
python exercice.py
```

Les notebooks s'ouvrent dans VS Code avec le kernel `.venv`, puis **Restart** et **Run All**.

**Ordre à respecter** : `exercice-08` produit `data/titanic_propre.csv`, utilisé par les exercices 09, 10 et 12.

## Données

- `data/titanic.csv` et `data/taxis.csv` : copies des jeux `titanic` et `taxis` de Seaborn ([seaborn-data](https://github.com/mwaskom/seaborn-data)). Les notebooks utilisent `sns.load_dataset()` et se replient sur ces copies si le réseau bloque GitHub.
- `data/titanic_propre.csv` : produit par le code de l'exercice 08, jamais modifié à la main.

## Principaux résultats

- Le sexe a plus pesé que la classe : 97 % des femmes de 1re classe ont survécu, contre 14 % des hommes de 3e classe.
- Cherbourg a le prix moyen le plus élevé, en grande partie parce que la moitié de ses passagers voyageaient en 1re classe.
- Pour les taxis, l'heure la plus chargée est 18 h et le prix d'une course est très lié à la distance (corrélation de 0,92).

![Survie selon la classe et le sexe](exercice-12/figures/02_survie_classe_sexe.png)
![Distance et prix des taxis](exercice-12/figures/05_distance_prix.png)
